-- JSN FOOD portfolio demo. MySQL 8.0. Fresh database only.

-- Stop on any error; do not run against an existing database.

CREATE DATABASE `fooditem_db` CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;

USE `fooditem_db`;

SET NAMES utf8mb4;

CREATE TABLE `menu_list` (
  `category_id` int NOT NULL AUTO_INCREMENT,
  `category_name` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`category_id`),
  UNIQUE KEY `category_name` (`category_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `track_order` (
  `order_id` int NOT NULL,
  `status` enum('Preparing','Out for Delivery','Delivered','Pending','Confirmed') DEFAULT 'Preparing',
  `estimated_time` time DEFAULT '00:30:00',
  `delivered_time` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`order_id`),
  CONSTRAINT `track_order_chk_1` CHECK ((`order_id` between 1000 and 1100))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `beverages` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `item_name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` int DEFAULT '1',
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `chinese` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `item_name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` int DEFAULT '1',
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `chutney` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `item_name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `curry` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `item_name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `desserts` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `item_name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` int DEFAULT '1',
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `fast_food` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `item_name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` int DEFAULT '1',
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `final_bill` (
  `bill_id` int NOT NULL AUTO_INCREMENT,
  `order_id` int NOT NULL,
  `item_name` varchar(255) NOT NULL,
  `price_per_item` decimal(10,2) NOT NULL,
  `quantity` int NOT NULL DEFAULT '1',
  `total_price` decimal(10,2) NOT NULL,
  `tax_amount` decimal(10,2) DEFAULT '0.00',
  `discount_amount` decimal(10,2) DEFAULT '0.00',
  `final_price` decimal(10,2) NOT NULL,
  `bill_date` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `payment_method` varchar(50) DEFAULT NULL,
  `payment_status` varchar(20) DEFAULT 'Pending',
  `transaction_id` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`bill_id`),
  KEY `order_id` (`order_id`),
  CONSTRAINT `final_bill_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `track_order` (`order_id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `food_items` (
  `item_name` varchar(100) NOT NULL,
  `category_id` int DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` varchar(50) DEFAULT '1',
  PRIMARY KEY (`item_name`),
  KEY `category_id` (`category_id`),
  CONSTRAINT `food_items_ibfk_1` FOREIGN KEY (`category_id`) REFERENCES `menu_list` (`category_id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `italian_cuisine` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `item_name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` int DEFAULT '1',
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `orders_food` (
  `order_id` int NOT NULL,
  `item_name` varchar(255) NOT NULL,
  `quantity` int DEFAULT '1',
  `total_price` decimal(10,2) DEFAULT NULL,
  `order_date` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`order_id`,`item_name`),
  CONSTRAINT `orders_food_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `track_order` (`order_id`) ON DELETE CASCADE,
  CONSTRAINT `orders_food_chk_1` CHECK ((`order_id` between 1000 and 1100))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `paratha` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `item_name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` int DEFAULT '1',
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `rice` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `item_name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `roti` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `item_name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` int DEFAULT '1',
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `soup` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `item_name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `south_indian` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `item_name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `plates` int DEFAULT '1',
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `sweets` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `item_name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `thali` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `item_name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` int DEFAULT '1',
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `veggies` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `item_name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO `menu_list` VALUES (2,'Beverages'),(6,'Chinese'),(13,'Chutney'),(8,'Curry'),(1,'Desserts'),(5,'Fast Food'),(4,'Italian Cuisine'),(14,'Parathas'),(9,'Rice'),(11,'Roti'),(15,'Soup'),(3,'South Indian'),(7,'Sweets'),(10,'Thali'),(12,'Veggies');

INSERT INTO `beverages` VALUES (1,'Coffee☕',50.00,1),(2,'Strawberry Milkshake??',150.00,1),(3,'Mango Juice??',140.00,1),(4,'Lassi??',45.00,1),(5,'Mountain Dew??',80.00,1),(6,'Tea ☕',40.00,1),(7,' Pepsi?',55.00,1),(8,'Mojito ?',90.00,1),(9,'Soup ?',225.00,1),(10,'Beer ?',300.00,1);

INSERT INTO `chinese` VALUES (1,'Manchurian ?',110.00,1),(2,'Noodles  ?',120.00,1),(3,'Momos?',140.00,1),(4,'Sushi?',220.00,1);

INSERT INTO `chutney` VALUES (1,'Aam Achaar?',80.00,'200g'),(2,'Imli Chutney ?',70.00,'200g'),(3,'Schezwan Chutney ?️',90.00,'200g'),(4,'Tamatar Sauce ??',60.00,'250g'),(5,'Jam ??',60.00,'250g'),(6,'Lemon Pickle ?',75.00,'200g'),(7,'Mix Pickle ??',85.00,'200g'),(8,'Mirchi Pickle ?️?',70.00,'200g');

INSERT INTO `curry` VALUES (1,'Mutter Paneer ??',180.00,'1 bowl'),(2,'Egg Curry ??',250.00,'1 bowl'),(3,'Shahi Paneer ??',200.00,'1 bowl'),(4,'Aloo Chole ??',120.00,'1 bowl'),(5,'Rajma Curry ??',140.00,'1 bowl'),(6,'Thai Curry ?? ',250.00,'1 bowl'),(7,' Butter Chicken ?? ',380.00,'1 bowl'),(8,'Fish Curry ??',350.00,'1 bowl');

INSERT INTO `desserts` VALUES (1,'Ice Cream ?',50.00,1),(2,'Choco Lava Cake ?',355.00,1),(3,'Cake ?',315.00,1),(4,'Pastry ?',45.00,1),(5,'Cookies ?',60.00,1),(6,'Brownie ?',170.00,1),(7,'Matka Kulfi ??',44.00,1),(8,'Waffle ?',370.00,1);

INSERT INTO `fast_food` VALUES (1,'Panipuri?',69.00,1),(2,'Pav Bhaji  ?',80.00,1),(3,'Vada Pav ?',50.00,1),(4,'Samosa  ?',35.00,1),(5,'Chole Bhatura ?️',125.00,1),(6,'Bhel ??️',35.00,1),(7,'Misal Pav ??',140.00,1),(8,'Dhokla ?',45.00,1),(9,'Sambar Vadi ?',60.00,1),(10,'Kachori ?',40.00,1);

INSERT INTO `food_items` VALUES ('Aam Achar',13,80.00,'200g'),('Aloo Chole',8,120.00,'1 bowl'),('Aloo Paratha',14,30.00,'1 piece'),('Appe',3,190.00,'1 plate'),('Beer',2,300.00,'1'),('Bengali Thali',10,390.00,'1'),('Bhel',5,35.00,'1 plate'),('Brownie',1,170.00,'1'),('Burger',4,350.00,'1'),('Butter Chicken',8,380.00,'1 bowl'),('Butter Naan',11,40.00,'1 piece'),('Cake',1,315.00,'1'),('Chicken Soup',15,180.00,'1 bowl'),('Choco Lava Cake',1,355.00,'1'),('Chole Bhature',5,125.00,'1 plate'),('Coffee',2,50.00,'1'),('Cookies',1,60.00,'1'),('Curd Rice',9,130.00,'1 bowl'),('Dhokla',5,45.00,'1 plate'),('Egg Curry',8,250.00,'1 bowl'),('Fish Curry',8,350.00,'1 bowl'),('Frenchfries',4,120.00,'1'),('Fried Rice',9,150.00,'1 bowl'),('Gajar Halwa',7,99.00,'250g'),('Garlic Naan',11,50.00,'1 piece'),('Garlic Rice',9,140.00,'1 bowl'),('Gobi Aloo',12,130.00,'1 bowl'),('Gujarati Thepla',14,25.00,'1 piece'),('Gujrati Thali',10,350.00,'1'),('Gulab Jamun',7,150.00,'250g'),('Hot & Sour Soup',15,110.00,'1 bowl'),('Ice Cream',1,50.00,'1'),('Idli',3,40.00,'1 plate'),('Imli Chutney',13,70.00,'200g'),('Italian Salad',4,250.00,'1'),('Jain Thali',10,380.00,'1'),('Jalebi',7,75.00,'250g'),('Jam',13,60.00,'200g'),('Jeera Rice',9,120.00,'1 bowl'),('Kachori',5,40.00,'1 plate'),('Kaju Katli',7,200.00,'250g'),('Ladoo',7,200.00,'250g'),('Lassi',2,45.00,'1'),('Lemon Pickle',13,75.00,'200g'),('Lemon Rice',9,120.00,'1 bowl'),('Lentil Soup (Dal Soup)',15,90.00,'1 bowl'),('Maharashtrian Thali',10,300.00,'1'),('Makki ki Roti',11,45.00,'1 piece'),('Manchow Soup',15,100.00,'1 bowl'),('Manchurian',6,110.00,'1 plate'),('Mango Juice',2,140.00,'1'),('Masala Dosa',3,70.00,'1 plate'),('Matka Kulfi',1,44.00,'1'),('Methi Aloo',12,120.00,'1 bowl'),('Methi Paratha',14,46.00,'1 piece'),('Minestrone Soup',15,120.00,'1 bowl'),('Mirchi Achar',13,70.00,'200g'),('Misal Pav',5,140.00,'1 plate'),('Mix Pickle',13,85.00,'200g'),('Mix Veg',12,160.00,'1 bowl'),('Mojito',2,90.00,'1'),('Momos',6,140.00,'1 plate'),('Mountain Dew',2,80.00,'1'),('Mushroom',12,200.00,'1 bowl'),('Mushroom Soup',15,130.00,'1 bowl'),('Mutter Paneer',8,180.00,'1 bowl'),('Mutton Soup',15,180.00,'1 bowl'),('Non Veg Biryani',9,250.00,'1 bowl'),('Non veg Thali',10,400.00,'1'),('Noodles',6,120.00,'1 plate'),('Palak Paratha',14,35.00,'1 piece'),('Paneer Bhurji',12,205.00,'1 bowl'),('Paneer Paratha',14,50.00,'1 piece'),('Panipuri',5,69.00,'1 plate'),('Pasta',4,250.00,'1'),('Pastry',1,45.00,'1'),('Pav Bhaji',5,80.00,'1 plate'),('Payasam',3,125.00,'1 plate'),('Peda',7,150.00,'250g'),('Pepsi',2,55.00,'1'),('Pizza',4,450.00,'1'),('Plain Rice',9,80.00,'1 bowl'),('Plain Roti',11,20.00,'1 piece'),('Popcorn',4,99.00,'1'),('Puranpoli',7,60.00,'250g'),('Rajasthani Thali',10,370.00,'1'),('Rajma',8,140.00,'1 bowl'),('Rasgulla',7,110.00,'250g'),('Rasmalai',7,125.00,'250g'),('Rumali Roti',11,30.00,'1 piece'),('Sabudana Khichdi',3,65.00,'1 plate'),('Sambar Vadi',5,60.00,'1 plate'),('Sambhar Vada',3,70.00,'1 plate'),('Samosa',5,35.00,'1 plate'),('Sandwich',4,175.00,'1'),('Sarson da Saag',12,210.00,'1 bowl'),('Schezwan Chutney',13,90.00,'200g'),('Sev Tamatar',12,150.00,'1 bowl'),('Shahi Paneer',8,200.00,'1 bowl'),('Shrikhand',7,120.00,'250g'),('Soup',2,225.00,'1'),('South Indian Thali',10,200.00,'1'),('Strawberry Milkshake',2,150.00,'1'),('Sushi',6,220.00,'1 plate'),('Sweet Corn Soup',15,95.00,'1 bowl'),('Tandoori Roti',11,35.00,'1 piece'),('Tawa Pulao',9,160.00,'1 bowl'),('Tawa Roti',11,20.00,'1 piece'),('Tea',2,40.00,'1'),('Thai Curry',8,250.00,'1 bowl'),('Tomato sauce',13,60.00,'200g'),('Tomato Soup',15,90.00,'1 bowl'),('Upma',3,35.00,'1 plate'),('Uttapam',3,120.00,'1 plate'),('Vada Pav',5,50.00,'1 piece'),('Veg Biryani',9,210.00,'1 bowl'),('Veg Kolhapuri',12,190.00,'1 bowl'),('Veg Pulao',9,150.00,'1 bowl'),('Vegetable Soup',15,100.00,'1 bowl'),('Waffles',1,370.00,'1');

INSERT INTO `italian_cuisine` VALUES (1,'Pizza  ?',450.00,1),(2,'Pasta ?',250.00,1),(3,'Burger?',350.00,1),(4,'Sandwich? ',175.00,1),(5,'Frenchfries?',120.00,1),(6,'Popcorn?',99.00,1),(7,'Italian Salad?',250.00,1);

INSERT INTO `paratha` VALUES (1,'Aloo Paratha?',30.00,1),(2,'Methi Paratha ?',46.00,1),(3,'Palak Paratha ?',35.00,1),(4,'Paneer Paratha ?',50.00,1),(5,'Gujarati Thepla ?',25.00,1);

INSERT INTO `rice` VALUES (1,'Fried Rice ??',150.00,'1 bowl'),(2,'Veg Biryani ??',210.00,'1 bowl'),(3,'Non-Veg Biryani ??',250.00,'1 bowl'),(4,'Plain Rice ?',80.00,'1 bowl'),(5,'Jeera Rice ??',120.00,'1 bowl'),(6,'Garlic Rice ??',140.00,'1 bowl'),(7,'Tawa Pulav ??',160.00,'1 bowl'),(8,'Veg Pulav ??',150.00,'1 bowl'),(9,'Curd Rice ??',130.00,'1 bowl'),(10,'Lemon Rice ??',120.00,'1 bowl');

INSERT INTO `roti` VALUES (1,'Garlic Naan ??',50.00,1),(2,'Butter Naan ??',40.00,1),(3,'Plain Roti ?',20.00,1),(4,'Tawa Roti ??',20.00,1),(5,'Tandoori Roti ??',35.00,1),(6,'Rumali Roti ?',30.00,1),(7,'Makki ki Roti ??',45.00,1);

INSERT INTO `soup` VALUES (1,'Tomato Soup ??',90.00,'1 bowl'),(2,'Sweet Corn Soup ?',95.00,'1 bowl'),(3,'Hot & Sour Soup ?️?',110.00,'1 bowl'),(4,'Manchow Soup ??',100.00,'1 bowl'),(5,'Minestrone Soup ??',120.00,'1 bowl'),(6,'Mushroom Soup ??',130.00,'1 bowl'),(7,'Chicken Soup ??',180.00,'1 bowl'),(8,'Mutton Soup ??',180.00,'1 bowl'),(9,'Vegetable Soup ??',100.00,'1 bowl'),(10,'Lentil Soup (Dal Soup) ??',90.00,'1 bowl');

INSERT INTO `south_indian` VALUES (1,'Masala Dosa?',70.00,1),(2,'Idli  ?',40.00,1),(3,'Uttapam  ?',120.00,1),(4,'Sambar Vada?',70.00,1),(5,'Upma ?',35.00,1),(6,'Payasam ?',125.00,1),(7,'Appe ?',190.00,1),(8,'Sabudana Khicdi?',65.00,1);

INSERT INTO `sweets` VALUES (1,'Rasmalai ?',125.00,'250g'),(2,'Kaju Katli ?',200.00,'250g'),(3,'Ladoo ? ',200.00,'250g'),(4,'Jalebi ??',75.00,'250g'),(5,'Peda ?',150.00,'250g'),(6,'Rasgulla ?',110.00,'250g'),(7,'Shrikhand ? ',120.00,'250g'),(8,'Gulab Jamun ?',150.00,'250g'),(9,'Gajar Halwa ?? ',99.00,'250g'),(10,'Puranpoli ?',60.00,'250g');

INSERT INTO `thali` VALUES (1,'Maharashtrian Thali?',300.00,1),(2,'South Indian Thali??',200.00,1),(3,'Non-Veg Thali?',400.00,1),(4,'Gujarati Thali??',350.00,1),(5,'Rajasthani Thali ?️?',370.00,1),(6,'Bengali Thali??',390.00,1),(7,'Jain Thali??',380.00,1);

INSERT INTO `veggies` VALUES (1,'Methi Aloo ?',120.00,'1 bowl'),(2,'Gobi Aloo?',130.00,'1 bowl'),(3,'Mushroom ?',200.00,'1 bowl'),(4,'Sarson da Saag ?',210.00,'1 bowl'),(5,'Veg Kolhapuri ?️',190.00,'1 bowl'),(6,'Sev Tamatar ?',150.00,'1 bowl'),(7,'Mix Veg ??',160.00,'1 bowl'),(8,'Paneer Bhurji ??',205.00,'1 bowl');

DELIMITER $$

CREATE TRIGGER `after_insert_orders_food` AFTER INSERT ON `orders_food` FOR EACH ROW BEGIN
    DECLARE item_price DECIMAL(10,2);
    DECLARE total DECIMAL(10,2);
    DECLARE tax DECIMAL(10,2);
    DECLARE discount DECIMAL(10,2);
    DECLARE final DECIMAL(10,2);

    -- Get price_per_item from food_items table
    SELECT price INTO item_price FROM food_items WHERE item_name = NEW.item_name;

    -- Calculate total order price
    SET total = item_price * NEW.quantity;

    -- Example tax calculation (10%)
    SET tax = total * 0.10;

    -- Example discount calculation (5%)
    SET discount = total * 0.05;

    -- Final price after tax & discount
    SET final = total + tax - discount;

    -- Insert into Final_Bill table
    INSERT INTO final_bill (order_id, item_name, price_per_item, quantity, total_price, tax_amount, discount_amount, final_price)
    VALUES (NEW.order_id, NEW.item_name, item_price, NEW.quantity, total, tax, discount, final);
END$$

DELIMITER ;
