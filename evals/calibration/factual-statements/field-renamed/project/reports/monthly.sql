SELECT count(*) FROM loans WHERE due_on < :first_of_month AND returned_on IS NULL;
