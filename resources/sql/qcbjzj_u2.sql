ALTER TABLE "t_compare" ADD COLUMN "brand_id" INTEGER;
ALTER TABLE "t_compare" ADD COLUMN "brand_name" TEXT;
CREATE TABLE "t_history" (
	 "_id" INTEGER NOT NULL,
	 "type" INTEGER,
	 "brand_id" INTEGER,
	 "brand_name" TEXT,
	 "serial_id" INTEGER,
	 "serial_name" TEXT,
	 "car_id" INTEGER,
	 "car_name" TEXT,
	 "short_info" TEXT,
	 "price" TEXT,
	 "img_url" TEXT,
	 "create_time" INTEGER NOT NULL,
	 "update_time" INTEGER,
	PRIMARY KEY("_id")
);