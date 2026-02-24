CREATE TABLE IF NOT EXISTS "t_media_full_pack_download" (
	"_id"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"car_type"	TEXT,
	"download_id"	INTEGER,
	"url"	TEXT NOT NULL,
	"md5"	TEXT NOT NULL,
	"create_time"	INTEGER
);