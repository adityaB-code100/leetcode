# Write your MySQL query statement below
select c.name as Customers 
from Customers c
where c.id not in (
    select s.id
    from Customers s inner join Orders o where s.id=o.customerId
);