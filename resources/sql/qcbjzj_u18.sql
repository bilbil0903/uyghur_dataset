ALTER TABLE "t_order" ADD COLUMN "attachment" TEXT;
ALTER TABLE "t_order" ADD COLUMN "order_id" TEXT NOT NULL DEFAULT "000";
ALTER TABLE "t_order" ADD COLUMN "entrance_page_id" TEXT;
ALTER TABLE "t_order" ADD COLUMN "entrance_page_name" TEXT;
ALTER TABLE "t_order" ADD COLUMN "client_created_time" INTEGER;
ALTER TABLE "t_order" ADD COLUMN "expected_price" INTEGER;