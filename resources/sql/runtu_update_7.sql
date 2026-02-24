DROP TABLE IF EXISTS "t_sync_item";
DROP TABLE IF EXISTS "t_question_record";
DROP TABLE IF EXISTS "t_question_wrong";
DROP TABLE IF EXISTS "t_question_favor";
DROP TABLE IF EXISTS "t_question_location";
DROP TABLE IF EXISTS "t_exam_record";
DROP TABLE IF EXISTS "t_exam_stash";

CREATE TABLE IF NOT EXISTS "t_sync_item" (
	"_id"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"group_id"	TEXT,
	"label_id"	INTEGER,
	"type"	TEXT NOT NULL,
	"data"	TEXT NOT NULL,
	"create_time"	INTEGER
);
CREATE TABLE IF NOT EXISTS "t_question_record" (
	"_id"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"group_id"	TEXT,
	"label_id"	INTEGER,
	"question_id"	TEXT,
	"is_wrong"	INTEGER,
	"type"	INTEGER
);
CREATE TABLE IF NOT EXISTS "t_question_wrong" (
	"_id"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"group_id"	TEXT,
	"label_id"	INTEGER,
	"question_id"	TEXT,
	"create_time"	INTEGER
);
CREATE TABLE IF NOT EXISTS "t_question_favor" (
	"_id"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"group_id"	TEXT,
	"label_id"	INTEGER,
	"question_id"	TEXT,
	"type"	INTEGER,
	"create_time"	INTEGER
);
CREATE TABLE IF NOT EXISTS "t_question_location" (
	"_id"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"group_id"	TEXT,
	"label_id"	INTEGER,
	"practice_type"	INTEGER NOT NULL,
	"question_id"	TEXT NOT NULL,
	"question_index"	INTEGER
);
CREATE TABLE IF NOT EXISTS "t_exam_record" (
	"_id"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"group_id"	TEXT,
	"label_id"	INTEGER,
	"uuid"	TEXT,
	"begin_time"	INTEGER,
	"end_time"	INTEGER,
	"exam_time"	INTEGER,
	"elapse_time"	INTEGER,
	"result"	INTEGER,
	"score"	INTEGER,
	"total_score"	INTEGER,
	"pass_score"	INTEGER,
	"all_ids"	TEXT,
	"wrong_ids"	TEXT,
	"answers"	TEXT,
	"is_delete"	INTEGER
);
CREATE TABLE IF NOT EXISTS "t_exam_stash" (
	"_id"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"group_id"	TEXT,
	"label_id"	INTEGER,
	"begin_time"	INTEGER,
	"exam_time"	INTEGER,
	"question_count"	INTEGER,
	"description"	INTEGER,
	"total_score"	INTEGER,
	"pass_score"	INTEGER,
	"single_score"	INTEGER,
	"multi_score"	INTEGER,
	"judge_score"	INTEGER,
	"elapse_time"	INTEGER,
	"all_ids"	TEXT,
	"wrong_ids"	TEXT,
	"answers"	TEXT,
	"current"	TEXT,
	"score"	INTEGER,
	"deduction"	INTEGER
);