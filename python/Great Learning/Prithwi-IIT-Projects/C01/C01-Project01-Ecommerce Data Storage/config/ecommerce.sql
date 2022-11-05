-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema mydb
-- -----------------------------------------------------
-- -----------------------------------------------------
-- Schema ecommerce_record
-- -----------------------------------------------------

-- -----------------------------------------------------
-- Schema ecommerce_record
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `ecommerce_record` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci ;
USE `ecommerce_record` ;

-- -----------------------------------------------------
-- Table `ecommerce_record`.`users`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `ecommerce_record`.`users` (
  `user_id` VARCHAR(10) NOT NULL,
  `user_email` VARCHAR(45) NOT NULL,
  `user_name` VARCHAR(45) NOT NULL,
  `user_password` VARCHAR(45) NOT NULL,
  `user_address` VARCHAR(45) NULL DEFAULT NULL,
  `is_vendor` TINYINT(1) NULL DEFAULT NULL,
  PRIMARY KEY (`user_id`))
ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_0900_ai_ci;


-- -----------------------------------------------------
-- Table `ecommerce_record`.`customer_leaderboard`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `ecommerce_record`.`customer_leaderboard` (
  `customer_id` VARCHAR(10) NOT NULL,
  `total_value` DOUBLE NOT NULL,
  `customer_name` VARCHAR(50) NOT NULL,
  `customer_email` VARCHAR(50) NOT NULL,
  INDEX `fk_customer_leaderboard_1` (`customer_id` ASC) VISIBLE,
  PRIMARY KEY (`customer_id`),
  CONSTRAINT `fk_customer_leaderboard_1`
    FOREIGN KEY (`customer_id`)
    REFERENCES `ecommerce_record`.`users` (`user_id`))
ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_0900_ai_ci;


-- -----------------------------------------------------
-- Table `ecommerce_record`.`orders`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `ecommerce_record`.`orders` (
  `order_id` INT NOT NULL,
  `total_value` DOUBLE NOT NULL,
  `customer_id` VARCHAR(10) NOT NULL,
  `vendor_id` VARCHAR(10) NOT NULL,
  `order_quantity` INT NOT NULL,
  `reward_point` INT NOT NULL,
  PRIMARY KEY (`order_id`),
  INDEX `fk_orders_1_idx` (`customer_id` ASC) VISIBLE,
  INDEX `fk_orders_2_idx` (`vendor_id` ASC) VISIBLE,
  CONSTRAINT `fk_orders_1`
    FOREIGN KEY (`customer_id`)
    REFERENCES `ecommerce_record`.`users` (`user_id`)
    ON DELETE RESTRICT
    ON UPDATE RESTRICT,
  CONSTRAINT `fk_orders_2`
    FOREIGN KEY (`vendor_id`)
    REFERENCES `ecommerce_record`.`users` (`user_id`))
ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_0900_ai_ci;


-- -----------------------------------------------------
-- Table `ecommerce_record`.`products`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `ecommerce_record`.`products` (
  `product_id` VARCHAR(45) NOT NULL,
  `product_name` VARCHAR(45) NOT NULL,
  `product_description` VARCHAR(100) NOT NULL,
  `vendor_id` VARCHAR(10) NOT NULL,
  `product_price` DOUBLE NOT NULL,
  `emi_available` VARCHAR(10) NOT NULL,
  PRIMARY KEY (`product_id`),
  INDEX `fk_products_1_idx` (`vendor_id` ASC) VISIBLE,
  CONSTRAINT `fk_products_1`
    FOREIGN KEY (`vendor_id`)
    REFERENCES `ecommerce_record`.`users` (`user_id`))
ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_0900_ai_ci;


SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;

