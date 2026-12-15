CREATE TABLE features (
	month date,
	market text,
	product_type text,
	sales float,
	total_sales float,
	share float,
	year int,
	month_num smallint,
	quarter smallint,
	price_per_gram float
);

-- loaded features file through import/export pgadmin feature

-- make sure it loaded correctly
select * from features;

/* 

market wide queries

*/ 

-- total sales by market
select 
	market,
	round(sum(sales)::numeric, 2)
from features
group by market;

-- total sales by market by year
select 
	market,
	year,
	round(sum(sales)::numeric, 2)
from features
group by market, year
order by year asc;

/*

Top performing months ranked

*/



select
	month,
	round(sum(sales)::numeric,2) as sales,
	dense_rank() over (order by sum(sales) desc) as sales_rank
from features
group by month
order by sales_rank asc
limit 3;


/* 

worst performing months ranked

*/

select
	month,
	round(sum(sales)::numeric,2) as sales,
	dense_rank() over (order by sum(sales) asc) as sales_rank
from features
group by month
order by sales_rank asc
limit 3;


/*

top performing product share by month 2023 - 2026

*/

select
	month,
	product_type, 
	share as product_share,
	dense_rank() over (order by share desc) as product_share_rank
from features
group by month, product_type, share
order by product_share_rank asc
limit 3;


/*

top performing product share by month 2025 - 2026

*/

select
	month,
	product_type, 
	share as product_share,
	dense_rank() over (order by share desc) as product_share_rank
from features
where year = 2025 or year = 2026
group by month, product_type, share
order by product_share_rank asc
limit 3;


/*

top performing product_types by month 2023 - 2026

*/

select
	month,
	product_type, 
	round(sum(sales)::numeric,2) as sales,
	dense_rank() over (order by sum(sales) desc) as product_sales_rank
from features
group by month, product_type
order by product_sales_rank asc
limit 3;

/*

top performing product_types by month 2025 - 2026

*/

select
	month,
	product_type, 
	round(sum(sales)::numeric,2) as sales,
	dense_rank() over (order by sum(sales) desc) as product_sales_rank
from features
where year = 2025 or year =2026
group by month, product_type
order by product_sales_rank asc
limit 3;

/*

resulting questions

*/


-- use power bi to find what product type had the largest increase in sales yoy
-- python, boxplot, to examine ppg by year
-- does the decrease in revenue for flower yoy exist in both au/medical mkts?  


