CREATE TABLE `t_clue_info` (`_id` INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL, `type` INTEGER, `info` TEXT NOT NULL);
CREATE INDEX idx_clue_info_type ON t_clue_info(type);