alter table "t_question_record" add "correctly_count" INTEGER;
alter table "t_question_record" add "clear_status" INTEGER;
alter table "t_exam_record" add "record_type" INTEGER;
alter table "t_exam_record" add "exam_type" TEXT;
alter table "t_exam_stash" add "record_type" INTEGER;
alter table "t_exam_stash" add "exam_type" TEXT;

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
	"exam_type" TEXT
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
