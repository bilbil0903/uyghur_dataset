CREATE TABLE "t_order" (
	 "_id" INTEGER NOT NULL,
	 "car_id" INTEGER,
	 "name" TEXT,
	 "city_code" TEXT,
	 "dealer_ids" INTEGER,
	 "phone" TEXT,
	 "gender" INTEGER,
	 "order_type" INTEGER,
	PRIMARY KEY("_id")
);