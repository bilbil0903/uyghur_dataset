ALTER TABLE "t_history" ADD COLUMN "extra" TEXT;
ALTER TABLE "t_history" ADD COLUMN "level" TEXT;
ALTER TABLE "t_history" ADD COLUMN "min_price" INTEGER DEFAULT 0;
ALTER TABLE "t_history" ADD COLUMN "max_price" INTEGER DEFAULT 0;

ALTER TABLE "t_favorite" ADD COLUMN "extra" TEXT;
ALTER TABLE "t_favorite" ADD COLUMN "level" TEXT;
ALTER TABLE "t_favorite" ADD COLUMN "min_price" INTEGER DEFAULT 0;
ALTER TABLE "t_favorite" ADD COLUMN "max_price" INTEGER DEFAULT 0;
ALTER TABLE "t_favorite" ADD COLUMN "sale_status" INTEGER;