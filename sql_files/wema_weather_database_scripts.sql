use master
go


-- drops database if exists
if exists (select * from sys.databases where name = 'wema_weather') 
begin
	drop database wema_weather
end


-- create database
create database wema_weather
go


-- put database in session
use wema_weather
go


-- create product schema
create schema location
go


-- create locations table
CREATE TABLE [location].[tbl_locations](
	[location_id] [int] IDENTITY(1,1) NOT NULL,
	[country] [varchar](200) NOT NULL,
	[isactive] [bit] NULL CONSTRAINT [check_tbl_locations_isactive] CHECK ([isactive] in (1,0)),
	[createddate] [datetime] NOT NULL CONSTRAINT [tbl_products_createddate]  DEFAULT (getdate()),
	[modifieddate] [datetime] NULL,
 CONSTRAINT [tbl_locations_location_id] PRIMARY KEY CLUSTERED 
(
	[location_id] ASC
)
) 
GO

insert into [location].[tbl_locations]([country],[isactive])
SELECT 'Nigeria' AS country, 1 AS [isactive]
UNION ALL SELECT 'United Kingdom', 1
UNION ALL SELECT 'Germany', 1
UNION ALL SELECT 'France', 1
UNION ALL SELECT 'United States of America', 1
UNION ALL SELECT 'Canada', 1
UNION ALL SELECT 'Australia', 1
UNION ALL SELECT 'New Zealand', 1
UNION ALL SELECT 'South Africa', 1
UNION ALL SELECT 'Ghana', 1
UNION ALL SELECT 'Kenya', 1
UNION ALL SELECT 'Uganda', 1
UNION ALL SELECT 'Egypt', 1
UNION ALL SELECT 'Morocco', 1
UNION ALL SELECT 'India', 1
UNION ALL SELECT 'China', 1
UNION ALL SELECT 'Japan', 1
UNION ALL SELECT 'South Korea', 1
UNION ALL SELECT 'Singapore', 1
UNION ALL SELECT 'Malaysia', 1
UNION ALL SELECT 'Brazil', 1
UNION ALL SELECT 'Argentina', 1
UNION ALL SELECT 'Mexico', 1
UNION ALL SELECT 'Spain', 1
UNION ALL SELECT 'Italy', 1
UNION ALL SELECT 'Netherlands', 1
UNION ALL SELECT 'Sweden', 1
UNION ALL SELECT 'Norway', 1
UNION ALL SELECT 'Switzerland', 1
UNION ALL SELECT 'United Arab Emirates', 1;
go

-- create product schema
create schema  weather
go


-- create locations table
CREATE TABLE [location].[tbl_weather_conditions](
	[weather_condition_id] [int] IDENTITY(1,1) NOT NULL,
	[location_id] [int] NOT NULL CONSTRAINT [fk_tbl_weather_conditions_tbl_locations_location_id] FOREIGN KEY ([location_id]) REFERENCES [location].[tbl_locations]([location_id]),
	[latitude] [varchar](200) NULL,
	[longitude] [varchar](200) NULL,
	[timezone] [varchar](200) NULL,
	[tempmax] [varchar](200) NULL,
	[tempmin] [varchar](200) NULL,
	[temp] [varchar](200) NULL,
	[feelslikemax] [varchar](200) NULL,
	[feelslikemin] [varchar](200) NULL,
	[feelslike] [varchar](200) NULL,
	[humidity] [varchar](200) NULL,
	[windspeed] [varchar](200) NULL,
	[conditions] [varchar](200) NULL,
	[date_read] datetime NULL,
	[createddate] [datetime] NOT NULL CONSTRAINT [tbl_weather_conditions_createddate]  DEFAULT (getdate())
 CONSTRAINT [tbl_weather_conditions_weather_condition_id] PRIMARY KEY CLUSTERED 
(
	[weather_condition_id] ASC
)
) 
GO

