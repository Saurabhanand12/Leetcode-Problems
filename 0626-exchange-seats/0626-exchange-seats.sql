select id,
case 
   when id % 2 = 1 and id = (select max(id) from Seat) then student

   when id % 2 = 1 then (select student from Seat s2 where s2.id = Seat.id + 1)

   when id % 2 = 0 then (select student from Seat s2 where s2.id = Seat.id - 1)
   end as student
from Seat;

-- Synced seamlessly with LeetHub Pro
-- Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
-- Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna