ALTER TABLE "t_order" ADD COLUMN "buy_plan_days" INTEGER DEFAULT 0;
CREATE TABLE "t_compare_temp" (
	 "_id" INTEGER NOT NULL,
	 "brand_id" INTEGER,
	 "brand_name" TEXT,
	 "serial_id" INTEGER,
	 "serial_name" TEXT,
	 "car_id" INTEGER UNIQUE,
	 "car_name" TEXT,
	 "car_full_name" TEXT,
	 "year" INTEGER,
	 "in_compare" INTEGER DEFAULT 0,
	 "price" TEXT,
	 "create_time" INTEGER NOT NULL,
	 "sync_status" INTEGER DEFAULT 0,
	PRIMARY KEY("_id")
);
INSERT INTO "t_compare_temp" SELECT * FROM "t_compare";
DROP TABLE "t_compare";
ALTER TABLE "t_compare_temp" RENAME TO "t_compare";