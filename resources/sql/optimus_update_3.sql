CREATE TABLE `t_car_modes_compare`(`_id` INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL, `board_time` TEXT, `brand` INTEGER, `brand_name` TEXT, `carid` INTEGER, `city` INTEGER, `city_name` TEXT, `create_time` INTEGER, `displacement` REAL, `gearbox` INTEGER, `imagesmall` TEXT, `is_deleted` INTEGER, `mileage` INTEGER, `model` INTEGER, `model_name` TEXT, `price` REAL, `seller_type` INTEGER, `series` INTEGER, `series_name` TEXT, `status` INTEGER, `style` TEXT, `time` INTEGER, `title` TEXT, `author_string` TEXT, `user` TEXT);
ALTER TABLE `t_car_browse_history` ADD COLUMN `author_string` TEXT;
ALTER TABLE `t_car_contact_history` ADD COLUMN `author_string` TEXT;
ALTER TABLE `t_car_favorite` ADD COLUMN `author_string` TEXT;
ALTER TABLE `t_sell_car_info` ADD COLUMN `author_string` TEXT;