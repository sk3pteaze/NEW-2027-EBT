# ==========================
# GOOGLE SHEETS
# ==========================

SPREADSHEET_ID = "1IShj4ksSrzu0ZELsu8fw8iA6TlQBsD_QeWY7ZO6twD0"

# ==========================
# WORKSHEETS
# ==========================

MASTER_SHEET = "COPY OF 2027"
LOG_SHEET = "LOG 2027"
SNAPSHOT_SHEET = "SNAPSHOT"
SYNC_HISTORY_SHEET = "SYNC_HISTORY"
MAPPING_WORKSHEET_NAME = "TAHAPAN MAPPING"
PROGRESS_SM = "PROGRESS SM"
PROGRESS_LOCAM_NEW = "PROGRESS LOCAM NEW"

# ==========================
# COLUMN MAPPING
# ==========================

COLUMN = {
    "sm": "LOCSM",
    "rlm": "RLM",
    "locam": "LOCAM",
    "cabang": "CAB",
    "proposal": "NAMA PROPOSAL ( SESUAI DI PROPOSAL ONLINE )",
    "type": "TYPE TOKO",
    "coding": "CODING",
    "progress": "TAHAPAN 2",
    "kota": "KOTA/KAB",
    "domain": "DOMAIN",
    "tahapan": "TAHAPAN",
    "pic": "PIC DEPT",
    "bulan_go": "BULAN GO",
    ##"master_progress": "MASTER PROGRESS",
    "progress_proposal" : "PROGRES PROPOSAL",
    "keterangan": "KETERANGAN",
    "est_notaris": "TGL ESTIMASI NOTARIS",
    "est_st": "TGL ESTIMASI SERAH TERIMA", 
    "est_renov": "TGL ESTIMASI RENOVASI",
    "r/f": "R/F"
}

COLUMN_INDEX = {
    "NAMA PROPOSAL": 5,
    "PIC DEPT": 12,
    "PROGRES PROPOSAL": 13,
    "REMARK": 14,
    "LAST UPDATE": 15,
    "LAST UPDATE BY": 16,
    "CREATED AT": 17
}

# ==========================
# MAPPING LOCAM -> RLM
# ==========================

LOCAM_TO_RLM = {
    "NAH": "MRI",
    "WDY": "MRI",
    "DIO": "ATN",
    "AJN": "ATN",
    "SMO": "ATN",
}

