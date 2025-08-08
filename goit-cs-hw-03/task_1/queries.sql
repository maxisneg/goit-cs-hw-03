-- 1. Отримати всі завдання певного користувача.
-- Замініть 1 на ID потрібного користувача.
SELECT * FROM tasks WHERE user_id = 1;

-- 2. Вибрати завдання за певним статусом.
-- Замініть 'new' на потрібний статус.
SELECT * FROM tasks WHERE status_id = (SELECT id FROM status WHERE name = 'new');

-- 3. Оновити статус конкретного завдання.
-- Замініть 1 на ID завдання, яке потрібно оновити.
UPDATE tasks SET status_id = (SELECT id FROM status WHERE name = 'in progress') WHERE id = 1;

-- 4. Отримати список користувачів, які не мають жодного завдання.
SELECT * FROM users WHERE id NOT IN (SELECT DISTINCT user_id FROM tasks);

-- 5. Додати нове завдання для конкретного користувача.
-- Замініть значення на потрібні.
INSERT INTO tasks (title, description, status_id, user_id) VALUES ('New Task Title', 'Task Description', (SELECT id FROM status WHERE name = 'new'), 2);

-- 6. Отримати всі завдання, які ще не завершено.
SELECT * FROM tasks WHERE status_id != (SELECT id FROM status WHERE name = 'completed');

-- 7. Видалити конкретне завдання.
-- Замініть 5 на ID завдання, яке потрібно видалити.
DELETE FROM tasks WHERE id = 5;

-- 8. Знайти користувачів з певною електронною поштою.
-- Замініть '%@example.com' на потрібний патерн.
SELECT * FROM users WHERE email LIKE '%@example.com';

-- 9. Оновити ім'я користувача.
-- Замініть 3 на ID користувача, якого потрібно оновити.
UPDATE users SET fullname = 'New Full Name' WHERE id = 3;

-- 10. Отримати кількість завдань для кожного статусу.
SELECT s.name, COUNT(t.id) AS task_count
FROM tasks t
JOIN status s ON t.status_id = s.id
GROUP BY s.name;

-- 11. Отримати завдання, які призначені користувачам з певною доменною частиною електронної пошти.
-- Замініть '%@example.com' на потрібний домен.
SELECT t.*
FROM tasks t
JOIN users u ON t.user_id = u.id
WHERE u.email LIKE '%@example.com';

-- 12. Отримати список завдань, що не мають опису.
SELECT * FROM tasks WHERE description IS NULL OR description = '';

-- 13. Вибрати користувачів та їхні завдання, які є у статусі 'in progress'.
SELECT u.fullname, t.title, t.description
FROM users u
JOIN tasks t ON u.id = t.user_id
JOIN status s ON t.status_id = s.id
WHERE s.name = 'in progress';

-- 14. Отримати користувачів та кількість їхніх завдань.
SELECT u.fullname, COUNT(t.id) AS task_count
FROM users u
LEFT JOIN tasks t ON u.id = t.user_id
GROUP BY u.fullname
ORDER BY task_count DESC;
