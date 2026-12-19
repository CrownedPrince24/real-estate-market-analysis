create database realestate;
use real_estate;
drop table customer;
create table customer (
	customerid varchar(10) not null primary key,
    Full_Names varchar(30) not null,
    entity int not null,
    sex varchar(3),
    country varchar(10),
    purpose varchar(10),
    deal_satisfaction int,
    mortgage varchar(20),
    a_source varchar(20),
    year_of_birth varchar(10));
select * from customer;
INSERT INTO customer VALUES
('C0110', 'Kareem Liu',	'1', 'F', 'USA', 'Home', '4',	'Yes',	'Website', '1968');

drop table properties;
create table properties (
	unique_id varchar(10) not null primary key,
    id varchar(10),
    building varchar(30),
    b_typeemployee varchar(10),
    property varchar(10),
    area varchar(10),
    price varchar(20),
    b_status varchar(10),
    customer_id varchar(20),
    year_sales varchar (10));
    
    select * from properties where id = '1';
    select * from properties;
    
    select * from customer left join properties on customer.customerid = properties.customer_id;

ALTER TABLE properties
ADD CONSTRAINT f_constraint
FOREIGN KEY (customer_id) 
REFERENCES properties (customer_id);
