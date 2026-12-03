-- MySQL dump 10.13  Distrib 8.0.44, for Win64 (x86_64)
--
-- Host: localhost    Database: adaptive_cybersecurity
-- ------------------------------------------------------
-- Server version	8.0.44

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `adaptive_decision_decisionhistory`
--

DROP TABLE IF EXISTS `adaptive_decision_decisionhistory`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `adaptive_decision_decisionhistory` (
  `id` int NOT NULL AUTO_INCREMENT,
  `threat_id` varchar(20) NOT NULL,
  `node_id` varchar(20) NOT NULL,
  `node_name` varchar(100) NOT NULL,
  `threat_type` varchar(50) NOT NULL,
  `risk_score` double NOT NULL,
  `risk_level` varchar(20) NOT NULL,
  `policy_name` varchar(100) NOT NULL,
  `action` varchar(20) NOT NULL,
  `utility_score` double NOT NULL,
  `decision_reason` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `mitigation_result` longtext NOT NULL,
  `mitigation_status` varchar(20) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `adaptive_decision_decisionhistory`
--

LOCK TABLES `adaptive_decision_decisionhistory` WRITE;
/*!40000 ALTER TABLE `adaptive_decision_decisionhistory` DISABLE KEYS */;
INSERT INTO `adaptive_decision_decisionhistory` VALUES (4,'TH001','N002','Web Server','DOS',0.835,'CRITICAL','Block High Risk Traffic','BLOCK',0,'Policy selected by the adaptive decision engine and mitigation was completed in simulation.','2026-09-24 06:01:16.428149','Suspicious traffic associated with the selected threat would be blocked.','COMPLETED'),(5,'TH002','N005','Security Camera','INTRUSION',0.785,'HIGH','Block High Risk Traffic','BLOCK',0,'Policy selected by the adaptive decision engine and mitigation was completed in simulation.','2026-09-24 06:24:17.373399','Suspicious traffic associated with the selected threat would be blocked.','COMPLETED');
/*!40000 ALTER TABLE `adaptive_decision_decisionhistory` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `adaptive_decision_mitigationrecord`
--

DROP TABLE IF EXISTS `adaptive_decision_mitigationrecord`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `adaptive_decision_mitigationrecord` (
  `id` int NOT NULL AUTO_INCREMENT,
  `threat_id` varchar(20) NOT NULL,
  `node_id` varchar(20) NOT NULL,
  `node_name` varchar(100) NOT NULL,
  `threat_type` varchar(50) NOT NULL,
  `risk_score` double NOT NULL,
  `risk_level` varchar(20) NOT NULL,
  `policy_name` varchar(100) NOT NULL,
  `action` varchar(20) NOT NULL,
  `mitigation_result` longtext NOT NULL,
  `status` varchar(20) NOT NULL,
  `executed_at` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `adaptive_decision_mitigationrecord`
--

LOCK TABLES `adaptive_decision_mitigationrecord` WRITE;
/*!40000 ALTER TABLE `adaptive_decision_mitigationrecord` DISABLE KEYS */;
INSERT INTO `adaptive_decision_mitigationrecord` VALUES (5,'TH001','N002','Web Server','DOS',0.835,'CRITICAL','Block High Risk Traffic','BLOCK','Suspicious traffic associated with the selected threat would be blocked.','COMPLETED','2026-09-24 06:01:16.401731'),(6,'TH002','N005','Security Camera','INTRUSION',0.785,'HIGH','Block High Risk Traffic','BLOCK','Suspicious traffic associated with the selected threat would be blocked.','COMPLETED','2026-09-24 06:24:17.364408');
/*!40000 ALTER TABLE `adaptive_decision_mitigationrecord` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `adaptive_decision_networklink`
--

DROP TABLE IF EXISTS `adaptive_decision_networklink`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `adaptive_decision_networklink` (
  `id` int NOT NULL AUTO_INCREMENT,
  `connection_strength` double NOT NULL,
  `status` varchar(20) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `destination_node_id` int NOT NULL,
  `source_node_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `adaptive_decision_networ_source_node_id_destinati_c417af59_uniq` (`source_node_id`,`destination_node_id`),
  KEY `adaptive_decision_ne_destination_node_id_846a06c3_fk_admin_mod` (`destination_node_id`),
  CONSTRAINT `adaptive_decision_ne_destination_node_id_846a06c3_fk_admin_mod` FOREIGN KEY (`destination_node_id`) REFERENCES `admin_module_node` (`id`),
  CONSTRAINT `adaptive_decision_ne_source_node_id_824ad4dd_fk_admin_mod` FOREIGN KEY (`source_node_id`) REFERENCES `admin_module_node` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `adaptive_decision_networklink`
--

LOCK TABLES `adaptive_decision_networklink` WRITE;
/*!40000 ALTER TABLE `adaptive_decision_networklink` DISABLE KEYS */;
INSERT INTO `adaptive_decision_networklink` VALUES (6,0.9,'ACTIVE','2026-09-23 12:54:14.579386',2,1),(7,0.75,'ACTIVE','2026-09-23 12:54:38.654076',3,1),(8,0.65,'ACTIVE','2026-09-23 12:54:56.788911',4,1),(9,0.55,'ACTIVE','2026-09-23 12:55:23.289372',5,1),(10,0.85,'ACTIVE','2026-09-23 12:55:44.897898',3,2),(11,0.8,'ACTIVE','2026-09-23 12:56:12.133753',4,2),(12,0.6,'ACTIVE','2026-09-23 12:56:40.873452',5,2),(13,0.7,'ACTIVE','2026-09-23 12:57:01.652813',4,3),(14,0.75,'ACTIVE','2026-09-23 12:57:15.814265',5,3),(15,0.65,'ACTIVE','2026-09-23 12:57:31.842448',5,4);
/*!40000 ALTER TABLE `adaptive_decision_networklink` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `admin_module_node`
--

DROP TABLE IF EXISTS `admin_module_node`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `admin_module_node` (
  `id` int NOT NULL AUTO_INCREMENT,
  `node_id` varchar(20) NOT NULL,
  `node_name` varchar(100) NOT NULL,
  `node_type` varchar(30) NOT NULL,
  `ip_address` char(39) NOT NULL,
  `trust_score` double NOT NULL,
  `vulnerability_score` double NOT NULL,
  `status` varchar(20) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `node_id` (`node_id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `admin_module_node`
--

LOCK TABLES `admin_module_node` WRITE;
/*!40000 ALTER TABLE `admin_module_node` DISABLE KEYS */;
INSERT INTO `admin_module_node` VALUES (1,'N001','Main Router','ROUTER','192.168.1.1',0.95,0.3,'ACTIVE','2026-09-22 15:44:56.687410','2026-09-22 15:44:56.687410'),(2,'N002','Web Server','SERVER','192.168.1.10',0.8,0.65,'ACTIVE','2026-09-22 15:45:44.812168','2026-09-22 15:45:44.812168'),(3,'N003','Database Server','DATABASE','192.168.1.20',0.9,0.55,'ACTIVE','2026-09-22 15:47:02.936563','2026-09-22 15:47:02.936563'),(4,'N004',' Employee PC','WORKSTATION','192.168.1.30',0.7,0.75,'ACTIVE','2026-09-22 15:48:24.178107','2026-09-22 15:50:10.244129'),(5,'N005','Security Camera','IOT','192.168.1.40',0.6,0.8,'ACTIVE','2026-09-22 15:49:25.318957','2026-09-22 15:49:25.318957');
/*!40000 ALTER TABLE `admin_module_node` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `admin_module_securitypolicy`
--

DROP TABLE IF EXISTS `admin_module_securitypolicy`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `admin_module_securitypolicy` (
  `id` int NOT NULL AUTO_INCREMENT,
  `policy_name` varchar(100) NOT NULL,
  `description` longtext NOT NULL,
  `action` varchar(20) NOT NULL,
  `priority` int NOT NULL,
  `protection_score` double NOT NULL,
  `enforcement_cost` double NOT NULL,
  `enabled` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `admin_module_securitypolicy`
--

LOCK TABLES `admin_module_securitypolicy` WRITE;
/*!40000 ALTER TABLE `admin_module_securitypolicy` DISABLE KEYS */;
INSERT INTO `admin_module_securitypolicy` VALUES (1,'Allow Trusted Network Traffic','','ALLOW',5,0.4,0.1,1,'2026-09-22 15:51:43.972195'),(2,'Monitor Suspicious Activity','','MONITOR',4,0.6,0.3,1,'2026-09-22 15:52:27.861609'),(3,'Restrict Medium Risk Node','','RESTRICT',3,0.75,0.5,1,'2026-09-22 15:53:10.478280'),(4,'Block High Risk Traffic','','BLOCK',2,0.9,0.7,1,'2026-09-22 15:53:52.197294'),(5,'Isolate Critical Threat Node','','ISOLATE',1,0.98,0.9,1,'2026-09-22 15:54:31.112966');
/*!40000 ALTER TABLE `admin_module_securitypolicy` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_group`
--

DROP TABLE IF EXISTS `auth_group`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_group`
--

LOCK TABLES `auth_group` WRITE;
/*!40000 ALTER TABLE `auth_group` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_group` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_group_permissions`
--

DROP TABLE IF EXISTS `auth_group_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group_permissions` (
  `id` int NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_group_permissions`
--

LOCK TABLES `auth_group_permissions` WRITE;
/*!40000 ALTER TABLE `auth_group_permissions` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_group_permissions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_permission`
--

DROP TABLE IF EXISTS `auth_permission`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=49 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_permission`
--

LOCK TABLES `auth_permission` WRITE;
/*!40000 ALTER TABLE `auth_permission` DISABLE KEYS */;
INSERT INTO `auth_permission` VALUES (1,'Can add log entry',1,'add_logentry'),(2,'Can change log entry',1,'change_logentry'),(3,'Can delete log entry',1,'delete_logentry'),(4,'Can view log entry',1,'view_logentry'),(5,'Can add permission',2,'add_permission'),(6,'Can change permission',2,'change_permission'),(7,'Can delete permission',2,'delete_permission'),(8,'Can view permission',2,'view_permission'),(9,'Can add group',3,'add_group'),(10,'Can change group',3,'change_group'),(11,'Can delete group',3,'delete_group'),(12,'Can view group',3,'view_group'),(13,'Can add user',4,'add_user'),(14,'Can change user',4,'change_user'),(15,'Can delete user',4,'delete_user'),(16,'Can view user',4,'view_user'),(17,'Can add content type',5,'add_contenttype'),(18,'Can change content type',5,'change_contenttype'),(19,'Can delete content type',5,'delete_contenttype'),(20,'Can view content type',5,'view_contenttype'),(21,'Can add session',6,'add_session'),(22,'Can change session',6,'change_session'),(23,'Can delete session',6,'delete_session'),(24,'Can view session',6,'view_session'),(25,'Can add node',7,'add_node'),(26,'Can change node',7,'change_node'),(27,'Can delete node',7,'delete_node'),(28,'Can view node',7,'view_node'),(29,'Can add security policy',8,'add_securitypolicy'),(30,'Can change security policy',8,'change_securitypolicy'),(31,'Can delete security policy',8,'delete_securitypolicy'),(32,'Can view security policy',8,'view_securitypolicy'),(33,'Can add threat',9,'add_threat'),(34,'Can change threat',9,'change_threat'),(35,'Can delete threat',9,'delete_threat'),(36,'Can view threat',9,'view_threat'),(37,'Can add decision history',10,'add_decisionhistory'),(38,'Can change decision history',10,'change_decisionhistory'),(39,'Can delete decision history',10,'delete_decisionhistory'),(40,'Can view decision history',10,'view_decisionhistory'),(41,'Can add mitigation record',11,'add_mitigationrecord'),(42,'Can change mitigation record',11,'change_mitigationrecord'),(43,'Can delete mitigation record',11,'delete_mitigationrecord'),(44,'Can view mitigation record',11,'view_mitigationrecord'),(45,'Can add network link',12,'add_networklink'),(46,'Can change network link',12,'change_networklink'),(47,'Can delete network link',12,'delete_networklink'),(48,'Can view network link',12,'view_networklink');
/*!40000 ALTER TABLE `auth_permission` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_user`
--

DROP TABLE IF EXISTS `auth_user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(30) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_user`
--

LOCK TABLES `auth_user` WRITE;
/*!40000 ALTER TABLE `auth_user` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_user` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_user_groups`
--

DROP TABLE IF EXISTS `auth_user_groups`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_user_groups` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`),
  CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_user_groups`
--

LOCK TABLES `auth_user_groups` WRITE;
/*!40000 ALTER TABLE `auth_user_groups` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_user_groups` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_user_user_permissions`
--

DROP TABLE IF EXISTS `auth_user_user_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_user_user_permissions` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_user_user_permissions`
--

LOCK TABLES `auth_user_user_permissions` WRITE;
/*!40000 ALTER TABLE `auth_user_user_permissions` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_user_user_permissions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_admin_log`
--

DROP TABLE IF EXISTS `django_admin_log`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint unsigned NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_admin_log`
--

LOCK TABLES `django_admin_log` WRITE;
/*!40000 ALTER TABLE `django_admin_log` DISABLE KEYS */;
/*!40000 ALTER TABLE `django_admin_log` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_content_type`
--

DROP TABLE IF EXISTS `django_content_type`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_content_type`
--

LOCK TABLES `django_content_type` WRITE;
/*!40000 ALTER TABLE `django_content_type` DISABLE KEYS */;
INSERT INTO `django_content_type` VALUES (10,'adaptive_decision','decisionhistory'),(11,'adaptive_decision','mitigationrecord'),(12,'adaptive_decision','networklink'),(1,'admin','logentry'),(7,'admin_module','node'),(8,'admin_module','securitypolicy'),(3,'auth','group'),(2,'auth','permission'),(4,'auth','user'),(5,'contenttypes','contenttype'),(6,'sessions','session'),(9,'threat_monitoring','threat');
/*!40000 ALTER TABLE `django_content_type` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_migrations`
--

DROP TABLE IF EXISTS `django_migrations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_migrations` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=22 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_migrations`
--

LOCK TABLES `django_migrations` WRITE;
/*!40000 ALTER TABLE `django_migrations` DISABLE KEYS */;
INSERT INTO `django_migrations` VALUES (1,'admin_module','0001_initial','2026-09-22 13:59:01.855973'),(2,'adaptive_decision','0001_initial','2026-09-22 13:59:01.991355'),(3,'contenttypes','0001_initial','2026-09-22 13:59:02.262724'),(4,'auth','0001_initial','2026-09-22 13:59:02.568341'),(5,'admin','0001_initial','2026-09-22 13:59:03.281931'),(6,'admin','0002_logentry_remove_auto_add','2026-09-22 13:59:03.445496'),(7,'admin','0003_logentry_add_action_flag_choices','2026-09-22 13:59:03.454210'),(8,'contenttypes','0002_remove_content_type_name','2026-09-22 13:59:03.574939'),(9,'auth','0002_alter_permission_name_max_length','2026-09-22 13:59:03.669775'),(10,'auth','0003_alter_user_email_max_length','2026-09-22 13:59:03.710561'),(11,'auth','0004_alter_user_username_opts','2026-09-22 13:59:03.726065'),(12,'auth','0005_alter_user_last_login_null','2026-09-22 13:59:03.816913'),(13,'auth','0006_require_contenttypes_0002','2026-09-22 13:59:03.825997'),(14,'auth','0007_alter_validators_add_error_messages','2026-09-22 13:59:03.841422'),(15,'auth','0008_alter_user_username_max_length','2026-09-22 13:59:03.933471'),(16,'auth','0009_alter_user_last_name_max_length','2026-09-22 13:59:04.013078'),(17,'auth','0010_alter_group_name_max_length','2026-09-22 13:59:04.027781'),(18,'auth','0011_update_proxy_permissions','2026-09-22 13:59:04.044125'),(19,'sessions','0001_initial','2026-09-22 13:59:04.078040'),(20,'threat_monitoring','0001_initial','2026-09-22 13:59:04.144145'),(21,'adaptive_decision','0002_auto_20260922_2153','2026-09-22 16:23:11.495547');
/*!40000 ALTER TABLE `django_migrations` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_session`
--

DROP TABLE IF EXISTS `django_session`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_session`
--

LOCK TABLES `django_session` WRITE;
/*!40000 ALTER TABLE `django_session` DISABLE KEYS */;
INSERT INTO `django_session` VALUES ('6dsz804sxk9dbc3d6g0vsq76kkm83rot','NWU1ZTQwYzAwMDAzOWExMWY3MTVmMmRhNDkzZDA2ZWEzMWQ3MjkxYzp7ImRlY2lzaW9uX2xvZ2dlZF9pbiI6dHJ1ZSwiZGVjaXNpb25fdXNlcm5hbWUiOiJkZWNpc2lvbiJ9','2026-10-09 07:26:28.567897');
/*!40000 ALTER TABLE `django_session` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `threat_monitoring_threat`
--

DROP TABLE IF EXISTS `threat_monitoring_threat`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `threat_monitoring_threat` (
  `id` int NOT NULL AUTO_INCREMENT,
  `threat_id` varchar(20) NOT NULL,
  `threat_type` varchar(30) NOT NULL,
  `threat_severity` double NOT NULL,
  `vulnerability` double NOT NULL,
  `suspicious_activity` double NOT NULL,
  `risk_score` double NOT NULL,
  `risk_level` varchar(20) NOT NULL,
  `status` varchar(20) NOT NULL,
  `description` longtext NOT NULL,
  `detected_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `node_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `threat_id` (`threat_id`),
  KEY `threat_monitoring_th_node_id_39be9dcb_fk_admin_mod` (`node_id`),
  CONSTRAINT `threat_monitoring_th_node_id_39be9dcb_fk_admin_mod` FOREIGN KEY (`node_id`) REFERENCES `admin_module_node` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `threat_monitoring_threat`
--

LOCK TABLES `threat_monitoring_threat` WRITE;
/*!40000 ALTER TABLE `threat_monitoring_threat` DISABLE KEYS */;
INSERT INTO `threat_monitoring_threat` VALUES (4,'TH001','DOS',0.9,0.65,0.95,0.835,'CRITICAL','ACTIVE','','2026-09-23 12:59:39.987699','2026-09-23 12:59:39.987699',2),(5,'TH002','INTRUSION',0.75,0.8,0.85,0.785,'HIGH','ACTIVE','','2026-09-23 13:02:28.479041','2026-09-23 13:02:28.479041',5);
/*!40000 ALTER TABLE `threat_monitoring_threat` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-09-25 16:41:21
