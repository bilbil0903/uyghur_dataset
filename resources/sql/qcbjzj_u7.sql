CREATE TABLE "t_auto_dealer" (
	 "_id" INTEGER NOT NULL,
	 "dealer_id" INTEGER UNIQUE NOT NULL,
	 "min_price" INTEGER,
	 "max_price" INTEGER,
	 "dealer_name" TEXT NOT NULL,
	 "sales_area_key" TEXT,
	 "logo" TEXT,
	 "cover" TEXT,
	 "address" TEXT,
	 "phone" TEXT,
	PRIMARY KEY("_id")
);