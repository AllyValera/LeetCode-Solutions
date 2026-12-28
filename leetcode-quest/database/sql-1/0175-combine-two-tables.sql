-- Problem: [0175] Combine Two Tables
-- Link: https://leetcode.com/problems/combine-two-tables/description/?envType=problem-list-v2&envId=db-db1-sql-i
-- Difficulty: Easy
-- Topic: SQL

SELECT p.firstName, p.lastName, a.city, a.state FROM Person p
LEFT JOIN Address a ON p.personId = a.personId;