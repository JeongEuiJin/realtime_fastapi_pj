CREATE TABLE IF NOT EXISTS pain_scores (
    time         TIMESTAMPTZ NOT NULL,
    patient_id   BIGINT      NOT NULL,
    pain_level   SMALLINT    NOT NULL,
    scale_type   TEXT        NOT NULL DEFAULT 'NRS',
    location     TEXT,
    CONSTRAINT pain_scores_patient_fk      FOREIGN KEY (patient_id) REFERENCES patients (id) ON DELETE CASCADE,
    CONSTRAINT pain_scores_level_chk       CHECK (pain_level BETWEEN 0 AND 10),
    CONSTRAINT pain_scores_scale_chk       CHECK (scale_type IN ('NRS', 'VAS', 'FLACC', 'Wong-Baker')),
    CONSTRAINT pain_scores_uniq            UNIQUE (patient_id, time)
);

SELECT create_hypertable(
    'pain_scores',
    by_range('time', INTERVAL '7 days'),
    if_not_exists => TRUE
);

SELECT add_dimension(
    'pain_scores',
    by_hash('patient_id', 4),
    if_not_exists => TRUE
);

CREATE INDEX IF NOT EXISTS pain_scores_patient_time_idx
    ON pain_scores (patient_id, time DESC);

COMMENT ON TABLE  pain_scores              IS '환자 통증 평가 시계열 데이터';
COMMENT ON COLUMN pain_scores.time         IS '평가 시각';
COMMENT ON COLUMN pain_scores.patient_id   IS '환자 식별자 (patients.id)';
COMMENT ON COLUMN pain_scores.pain_level   IS '통증 점수 (0-10)';
COMMENT ON COLUMN pain_scores.scale_type   IS '평가 척도 (NRS: 숫자, VAS: 시각, FLACC: 소아, Wong-Baker: 얼굴)';
COMMENT ON COLUMN pain_scores.location     IS '통증 부위 (예: 흉부, 복부)';

ALTER TABLE pain_scores SET (
    timescaledb.compress,
    timescaledb.compress_segmentby = 'patient_id',
    timescaledb.compress_orderby   = 'time DESC'
);

SELECT add_compression_policy('pain_scores', INTERVAL '30 days', if_not_exists => TRUE);

SELECT add_retention_policy('pain_scores', INTERVAL '730 days', if_not_exists => TRUE);