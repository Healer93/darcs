District Assembly Revenue Collection System
Project Documentation

## Introduction
The DARCS District Assembly Revenue Collection System is a web-based application developed using Django Framework (HTML, CSS, Java Script for frontend and Python for backend. The system was designed to assist in the management of tenants, properties, and rent payments.
The application provides administrators/users with the ability to register tenants, manage property records, upload payment and tenant records using CSV files, record and search payment information, and generate downloadable payment templates.
The system automates manual processes involved in property management and improves efficiency, accuracy, and data accessibility.

## Project Background
Many Local Assemblies in Ghana still rely on manual record keeping methods such as notebooks, spreadsheets, and paper files to manage tenant and payment records. These traditional methods often lead to:
•	Loss of records
•	Difficulty searching for tenant information
•	Errors in payment calculations
•	Poor data organization
•	Time-consuming administrative processes
To solve these problems, the DARCS Property Management System was developed to digitize and automate property and payment management activities.

## Problem Statement
Managing tenant and payment records manually creates several challenges including:
•	Difficulty tracking monthly payments
•	Inaccurate records
•	Duplicate data entry
•	Slow retrieval of information
•	Difficulty generating reports
•	Poor data security
There was therefore the need to develop a computerized system capable of managing property and payment information efficiently.

## Aim of the Project
The aim of the project is to develop a web-based property management system that enables Local Assemblies in Ghana to efficiently manage tenants, properties, payment records, and ultimately track the IGF of all Local assemblies in Ghana.

## Objectives of the Project
The objectives of the project are:
1.	To register and manage tenant information.
2.	To manage property records.
3.	To record and track rent payments.
4.	To enable CSV upload of payment records.
5.	To provide search and filtering functionalities.
6.	To improve data storage and accessibility.
7.	To reduce manual errors in record management.

## Scope of the Project
The system focuses on:
•	Tenant registration
•	Property management
•	Payment management
•	CSV payment upload
•	CSV tenant upload
•	Payment record search and filtering
•	Admin dashboard management
The system is intended for use by administrators, property management staff, and revenue collectors

## Technologies Used
The following technologies were used in the development of the project:
Technology	Purpose
Python	Backend programming
Django	Web framework
HTML	Structure of web pages
CSS	Styling and design
JavaScript	Client-side interactions
MySQL	Database management
Django Admin	Administrative interface
CSV Module	CSV file processing


## System Requirements
Hardware Requirements
•	Computer system
•	Minimum 2GB RAM
•	At least 10GB storage
•	Internet browser
Software Requirements
•	Python 3.11 or higher
•	Django 5.x
•	Visual Studio Code
•	Web browser (Chrome, Firefox, Edge)

## System Analysis and Design
Existing System
The existing system relied mainly on manual processes and spreadsheets for managing tenant and payment records.
Problems Identified
•	Data redundancy
•	Poor record security
•	Slow data retrieval
•	Human errors
•	Difficulty generating reports
Proposed System
The proposed system automates the entire property management process through a centralized web-based platform.
Benefits of the Proposed System
•	Faster data processing
•	Improved security
•	Easy search and filtering
•	Better data organization
•	Reduced paperwork

## Database Design
The system uses MySQL database.
Registration Table
Stores tenant information.
Fields
•	firstname
•	lastname
•	othernames
•	occupation
•	residentialaddress
•	id_number
•	property_location
•	property_number
•	monthly_amount
# Property Table
Stores property information.
Fields
•	property_number
•	property_type
•	property_location
•	status
# Payment Table
Stores payment information.
Fields
•	year
•	month
•	property_number
•	amount_due
•	amount_paid
•	receipt_number
•	payment_date
## System Features
Tenant Registration
The system allows administrators to register tenants by entering their personal and property details.
Property Management
Administrators can manage property information including property numbers, locations, and status.
Payment Management
The system records and stores payment information.
CSV Upload
Administrators can upload multiple payment records at once using CSV files.
CSV Template Download
The system provides downloadable CSV templates for easier data formatting before upload.
Search Functionality
The system supports searching payment records using:
•	Year
•	Month
•	Property Number
Filter Functionality
Administrators can filter payment records based on year and month.

## System Modules
# Admin Module
Responsible for:
•	Managing users and authentication
•	Managing tenants
•	Managing payments
•	Uploading CSV files
•	Viewing reports
# Payment Module
Responsible for:
•	Recording payments
•	Uploading payment CSV files
•	Viewing payment history
# Property Module
Responsible for:
•	Managing property details
•	Tracking property status

# Dashboard and Analytics Module
Responsible for:
•	Displaying charts and statistics
•	Monitoring payment trends
•	Viewing revenue summaries
•	Supporting decision making through visual analytics

# Multi-User Role Module
Responsible for:
•	Role-based access control
•	Managing administrators and staff permissions
•	Securing sensitive system operations

## Implementation
The project was implemented using Django Framework.
Steps Involved
1.	Project setup using Django.
2.	Creation of models.
3.	Database migration.
4.	Admin panel customization.
5.	Development of CSV upload functionality.
6.	Creation of templates and styling.
7.	Testing and debugging.
CSV Upload Process
The CSV upload feature allows administrators to upload multiple payment records into the database.
Process
1.	User clicks the Upload CSV button.
2.	A popup form appears.
3.	User selects a CSV file.
4.	The system validates the file.
5.	Records are processed and saved into the database.

## Testing
The system was tested to ensure all functionalities worked correctly.
Types of Testing Performed
Unit Testing
Individual components were tested independently.
Integration Testing
Different modules were tested together.
User Interface Testing
The appearance and responsiveness of the system were tested.
Functional Testing
Features such as:
•	CSV upload
•	Search functionality
•	Payment recording
•	Template download
were tested successfully.

## Challenges Encountered
During the development process, several challenges were encountered including:
•	CSRF token errors
•	CSV formatting inconsistencies
•	Date format conversion issues
•	URL routing errors
•	Django admin customization challenges
•	JavaScript popup integration issues
These issues were resolved through debugging and proper configuration.

## Future Improvements
Future improvements may include:
•	User authentication for tenants
•	Online payment integration
•	Automated receipt generation
•	SMS and email notifications
•	Report generation in PDF format

