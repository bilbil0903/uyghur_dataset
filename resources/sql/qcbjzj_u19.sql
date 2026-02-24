CREATE TABLE "t_tpc_log" (
    "_id" INTEGER NOT NULL,
    "type" INTEGER NOT NULL,
    "content" TEXT,
    "status" INTEGER DEFAULT 0,
    "create_time" INTEGER,
    PRIMARY KEY("_id")
);