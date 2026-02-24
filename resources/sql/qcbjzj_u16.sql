CREATE TABLE "t_search_history" (
	 "_id" INTEGER NOT NULL,
	 "search_key_id" TEXT,
	 "search_type" TEXT,
	 "brand_logo_url" TEXT,
	 "search_string" TEXT NOT NULL,
	PRIMARY KEY("_id")
);