import os
import sys
import re
import pickle
import yaml
from functools import lru_cache

import numpy as np
import pandas as pd
from tqdm import tqdm

BENCH_REPO = os.path.expanduser("~/treeuq-fyp/mimic3-benchmarks")
TASK_DIR = os.path.expanduser("~/treeuq-fyp/data/in-hospital-mortality")
ROOT_DIR = os.path.expanduser("~/treeuq-fyp/data/mimic3-root")
RAW_MIMIC_DIR = os.path.expanduser(
    "~/treeuq-fyp/data/mimic-iii-1.4/mimic-iii-clinical-database-1.4"
)
OUT_DIR = os.path.expanduser("~/treeuq-fyp/data/trustissues-mimic/not_scaled")

FEATURE_NAMES_PATH = os.path.expanduser(
    "~/treeuq-fyp/ehr_ood_detection/data/feature_names/common_mimic_params.pkl"
)

sys.path.insert(0, BENCH_REPO)

from mimic3benchmark.readers import InHospitalMortalityReader
from mimic3benchmark.preprocessing import (
    add_hcup_ccs_2015_groups,
    make_phenotype_label_matrix,
)
from mimic3models import common_utils


SOURCE_VARIABLES = [
    "Diastolic blood pressure",
    "Fraction inspired oxygen",
    "Glascow coma scale eye opening",
    "Glascow coma scale motor response",
    "Glascow coma scale total",
    "Glascow coma scale verbal response",
    "Glucose",
    "Heart Rate",
    "Mean blood pressure",
    "Oxygen saturation",
    "Respiratory rate",
    "Systolic blood pressure",
    "Temperature",
    "pH",
]

WINDOWS = [
    "full",
    r"first_10\%",
    r"first_25\%",
    r"first_50\%",
    r"last_10\%",
    r"last_25\%",
    r"last_50\%",
]

STATS = ["min", "max", "mean", "np.std", "skew", "count"]

FEATURES_PER_VARIABLE = 42


# -----------------------------
# Exact Trust Issues feature names
# -----------------------------

with open(FEATURE_NAMES_PATH, "rb") as f:
    EXPECTED_FEATURES = list(pickle.load(f))

GENERATED_FEATURES = [
    f"{variable}, {window}, {stat}"
    for variable in SOURCE_VARIABLES
    for window in WINDOWS
    for stat in STATS
]

if len(GENERATED_FEATURES) != 588:
    raise RuntimeError("Generated feature count is not 588.")

if set(GENERATED_FEATURES) != set(EXPECTED_FEATURES):
    raise RuntimeError("588 feature names do not match Trust Issues.")


# -----------------------------
# Admission type from RAW MIMIC
# -----------------------------

raw_admissions = pd.read_csv(
    os.path.join(RAW_MIMIC_DIR, "ADMISSIONS.csv"),
    usecols=["HADM_ID", "ADMISSION_TYPE"],
)

admission_type_by_hadm = (
    raw_admissions
    .drop_duplicates("HADM_ID")
    .set_index("HADM_ID")["ADMISSION_TYPE"]
    .to_dict()
)


# -----------------------------
# Rebuild HCUP phenotype matrix
# using official benchmark code
# -----------------------------

all_diagnoses = pd.read_csv(
    os.path.join(ROOT_DIR, "all_diagnoses.csv")
)

all_stays = pd.read_csv(
    os.path.join(ROOT_DIR, "all_stays.csv")
)

hcup_path = os.path.join(
    BENCH_REPO,
    "mimic3benchmark",
    "resources",
    "hcup_ccs_2015_definitions.yaml",
)

with open(hcup_path, "r") as f:
    hcup_definitions = yaml.safe_load(f)

phenotypes = add_hcup_ccs_2015_groups(
    all_diagnoses.copy(),
    hcup_definitions,
)

PHENOTYPE_MATRIX = make_phenotype_label_matrix(
    phenotypes,
    all_stays,
)


@lru_cache(maxsize=None)
def read_stays(split_root, subject_id):
    return pd.read_csv(
        os.path.join(
            ROOT_DIR,
            split_root,
            str(subject_id),
            "stays.csv",
        )
    )


def get_static_features(filename, split_name):

    match = re.match(
        r"(\d+)_episode(\d+)_timeseries\.csv",
        filename,
    )

    if match is None:
        raise RuntimeError(f"Unexpected filename: {filename}")

    subject_id = int(match.group(1))
    episode_no = int(match.group(2))

    split_root = "test" if split_name == "test" else "train"

    subject_dir = os.path.join(
        ROOT_DIR,
        split_root,
        str(subject_id),
    )

    episode = pd.read_csv(
        os.path.join(
            subject_dir,
            f"episode{episode_no}.csv",
        )
    )

    if len(episode) != 1:
        raise RuntimeError(
            f"Expected 1 row for {filename}, got {len(episode)}"
        )

    row = episode.iloc[0]

    icustay_id = int(row["Icustay"])

    stays = read_stays(split_root, subject_id)

    stay = stays.loc[
        stays["ICUSTAY_ID"] == icustay_id
    ]

    if len(stay) != 1:
        raise RuntimeError(
            f"Could not uniquely locate ICU stay {icustay_id}"
        )

    stay = stay.iloc[0]

    hadm_id = int(stay["HADM_ID"])

    admission_type = admission_type_by_hadm.get(hadm_id, "")

    # Trust Issues defines one group as Emergency/Urgent
    # but maps that group to ADMISSION_TYPE == "EMERGENCY".
    if admission_type == "URGENT":
        admission_type = "EMERGENCY"

    gender_map = {
        0: "",
        1: "F",
        2: "M",
        3: "OTHER",
    }

    gender_code = int(row["Gender"])

    static = {
        "ADMISSION_TYPE": admission_type,
        "Ethnicity": int(row["Ethnicity"]),
        "GENDER": gender_map.get(gender_code, ""),
        "Age": row["Age"],
        "Height": row["Height"],
        "Weight": row["Weight"],
        "Length of Stay": row["Length of Stay"],
        "Mortality": row["Mortality"],
    }

    # Add HCUP phenotype indicators expected by Trust Issues.
    if icustay_id in PHENOTYPE_MATRIX.index:
        phenotype_row = PHENOTYPE_MATRIX.loc[icustay_id]

        for col, value in phenotype_row.items():
            static[col] = value

    return static


def build_split(split_name):

    if split_name == "test":
        dataset_dir = os.path.join(TASK_DIR, "test")
    else:
        dataset_dir = os.path.join(TASK_DIR, "train")

    listfile = os.path.join(
        TASK_DIR,
        f"{split_name}_listfile.csv",
    )

    reader = InHospitalMortalityReader(
        dataset_dir=dataset_dir,
        listfile=listfile,
    )

    n = reader.get_number_of_examples()

    rows = []
    batch_size = 256

    for start in tqdm(
        range(0, n, batch_size),
        desc=f"Building {split_name}",
    ):

        count = min(batch_size, n - start)

        chunk = common_utils.read_chunk(reader, count)

        # Official benchmark feature extraction.
        all_features = common_utils.extract_features_from_rawdata(
            chunk["X"],
            chunk["header"],
            period="all",
            features="all",
        )

        channels = list(chunk["header"][1:])

        expected_width = len(channels) * FEATURES_PER_VARIABLE

        if all_features.shape[1] != expected_width:
            raise RuntimeError(
                f"Unexpected feature width "
                f"{all_features.shape[1]}, expected {expected_width}"
            )

        reshaped = all_features.reshape(
            len(all_features),
            len(channels),
            FEATURES_PER_VARIABLE,
        )

        selected_indices = [
            channels.index(variable)
            for variable in SOURCE_VARIABLES
        ]

        selected = reshaped[
            :,
            selected_indices,
            :
        ].reshape(len(all_features), 588)

        feature_df = pd.DataFrame(
            selected,
            columns=GENERATED_FEATURES,
        )

        # Exact column order expected by Trust Issues.
        feature_df = feature_df[EXPECTED_FEATURES]

        feature_df["y"] = np.asarray(
            chunk["y"],
            dtype=int,
        )

        static_rows = [
            get_static_features(name, split_name)
            for name in chunk["name"]
        ]

        static_df = pd.DataFrame(static_rows)

        feature_df = pd.concat(
            [
                feature_df.reset_index(drop=True),
                static_df.reset_index(drop=True),
            ],
            axis=1,
        )

        rows.append(feature_df)

    return pd.concat(rows, ignore_index=True)


print("Building official benchmark-derived Trust Issues features...")

train_df = build_split("train")
val_df = build_split("val")
test_df = build_split("test")

os.makedirs(OUT_DIR, exist_ok=True)

train_df.to_csv(
    os.path.join(
        OUT_DIR,
        "train_data_processed_w_static.csv",
    )
)

test_df.to_csv(
    os.path.join(
        OUT_DIR,
        "test_data_processed_w_static.csv",
    )
)

val_df.to_csv(
    os.path.join(
        OUT_DIR,
        "val_data_processed_w_static.csv",
    )
)

print()
print("DONE")
print("Train:", train_df.shape)
print("Val  :", val_df.shape)
print("Test :", test_df.shape)
print("Total:", len(train_df) + len(val_df) + len(test_df))
print("Model features:", len(EXPECTED_FEATURES))
print("Output:", OUT_DIR)
