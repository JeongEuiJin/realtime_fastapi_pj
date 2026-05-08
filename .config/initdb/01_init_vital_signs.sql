CREATE EXTENSION IF NOT EXISTS timescaledb;

CREATE TABLE IF NOT EXISTS vital_signs (
    time          TIMESTAMPTZ       NOT NULL,
    patient_id    BIGINT            NOT NULL,
    hr            SMALLINT,
    bp_systolic   SMALLINT,
    bp_diastolic  SMALLINT,
    spo2          SMALLINT,
    rr            SMALLINT,
    bt            NUMERIC(4, 2),
    CONSTRAINT vital_signs_patient_fk      FOREIGN KEY (patient_id) REFERENCES patients (id) ON DELETE CASCADE,
    CONSTRAINT vital_signs_hr_chk           CHECK (hr           BETWEEN 0 AND 300),
    CONSTRAINT vital_signs_bp_systolic_chk  CHECK (bp_systolic  BETWEEN 0 AND 300),
    CONSTRAINT vital_signs_bp_diastolic_chk CHECK (bp_diastolic BETWEEN 0 AND 200),
    CONSTRAINT vital_signs_spo2_chk         CHECK (spo2         BETWEEN 0 AND 100),
    CONSTRAINT vital_signs_rr_chk           CHECK (rr           BETWEEN 0 AND 80),
    CONSTRAINT vital_signs_bt_chk           CHECK (bt           BETWEEN 20.00 AND 45.00),
    CONSTRAINT vital_signs_uniq             UNIQUE (patient_id, time)
);

SELECT create_hypertable(
    'vital_signs',
    by_range('time', INTERVAL '1 day'),
    if_not_exists => TRUE
);

SELECT add_dimension(
    'vital_signs',
    by_hash('patient_id', 4),
    if_not_exists => TRUE
);

CREATE INDEX IF NOT EXISTS vital_signs_patient_time_idx
    ON vital_signs (patient_id, time DESC);

COMMENT ON TABLE  vital_signs               IS '환자 활력징후(Vital Signs) 시계열 데이터';
COMMENT ON COLUMN vital_signs.time          IS '측정 시각 (UTC, TIMESTAMPTZ)';
COMMENT ON COLUMN vital_signs.patient_id    IS '환자 식별자';
COMMENT ON COLUMN vital_signs.hr            IS '심박수 (Heart Rate, beats/min)';
COMMENT ON COLUMN vital_signs.bp_systolic   IS '수축기 혈압 (Systolic Blood Pressure, mmHg)';
COMMENT ON COLUMN vital_signs.bp_diastolic  IS '이완기 혈압 (Diastolic Blood Pressure, mmHg)';
COMMENT ON COLUMN vital_signs.spo2          IS '산소포화도 (SpO2, %)';
COMMENT ON COLUMN vital_signs.rr            IS '호흡수 (Respiratory Rate, breaths/min)';
COMMENT ON COLUMN vital_signs.bt            IS '체온 (Body Temperature, °C)';

ALTER TABLE vital_signs SET (
    timescaledb.compress,
    timescaledb.compress_segmentby = 'patient_id',
    timescaledb.compress_orderby   = 'time DESC'
);

SELECT add_compression_policy('vital_signs', INTERVAL '7 days', if_not_exists => TRUE);

SELECT add_retention_policy('vital_signs', INTERVAL '365 days', if_not_exists => TRUE);