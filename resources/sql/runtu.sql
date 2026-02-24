create TABLE IF NOT EXISTS "t_sync_item" (
	"_id"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"group_id"	TEXT,
	"label_id"	INTEGER,
	"type"	TEXT NOT NULL,
	"data"	TEXT NOT NULL,
	"create_time"	INTEGER
);
create TABLE IF NOT EXISTS "t_question_record" (
	"_id"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"group_id"	TEXT,
	"label_id"	INTEGER,
	"question_id"	TEXT,
	"is_wrong"	INTEGER,
	"type"	INTEGER,
	"correctly_count"	INTEGER,
	"clear_status" INTEGER
);
create TABLE IF NOT EXISTS "t_question_wrong" (
	"_id"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"group_id"	TEXT,
	"label_id"	INTEGER,
	"question_id"	TEXT,
	"create_time"	INTEGER
);
create TABLE IF NOT EXISTS "t_question_favor" (
	"_id"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"group_id"	TEXT,
	"label_id"	INTEGER,
	"question_id"	TEXT,
	"type"	INTEGER,
	"create_time"	INTEGER
);
create TABLE IF NOT EXISTS "t_question_location" (
	"_id"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"group_id"	TEXT,
	"label_id"	INTEGER,
	"practice_type"	INTEGER NOT NULL,
	"question_id"	TEXT NOT NULL,
	"question_index"	INTEGER
);
create TABLE IF NOT EXISTS "t_exam_record" (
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
	"is_delete"	INTEGER,
	"record_type" INTEGER,
	"exam_type" TEXT,
	"exam_room_type" INTEGER
);
create TABLE IF NOT EXISTS "t_exam_stash" (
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
	"deduction"	INTEGER,
	"record_type" INTEGER,
	"exam_type" TEXT,
	"exam_room_type" INTEGER
);
create TABLE IF NOT EXISTS "t_exam_drop" (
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
	"deduction"	INTEGER,
	"record_type" INTEGER,
	"exam_type" TEXT,
	"exam_room_type" INTEGER
);
create TABLE IF NOT EXISTS "t_media_full_pack_download" (
	"_id"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"car_type"	TEXT,
	"download_id"	INTEGER,
	"url"	TEXT NOT NULL,
	"md5"	TEXT NOT NULL,
	"create_time"	INTEGER
);
create TABLE IF NOT EXISTS "t_exercise_result" (
	"_id"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"group_id"	TEXT,
	"label_id"	INTEGER,
	"practice_time"	INTEGER,
	"end_time"	INTEGER,
	"all_ids"	TEXT,
	"wrong_ids"	TEXT,
	"answers"	TEXT,
	"practice_model" TEXT
);