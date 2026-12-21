# Lab 1 — Requirements

## Use case diagram

![Use case diagram](use-case-diagram.svg)

Source: [use-case-diagram.puml](use-case-diagram.puml)

| Actor | Kind | What they want from the system |
|---|---|---|
| **Employee** | primary, a person | повідомити про проблему й отримати її розв'язання |
| **Support Engineer** | primary, a person | бачити заявки, брати їх у роботу й розв'язувати |
| **E-mail Service** | supporting, an external system | система надсилає через нього повідомлення про події із заявкою |

## Use case specification: UC1 Submit Ticket

| Field | Content |
|---|---|
| **Primary actor** | Employee |
| **Level** | user goal |
| **Precondition** | Співробітник увійшов у систему. |
| **Success guarantee** | Заявку цього співробітника збережено зі статусом New. Повідомлення для інженерів підтримки відповідної категорії збережено й буде надіслано. |

**Main success scenario**

1. Employee повідомляє, що хоче подати заявку про проблему.
2. System показує категорії та обладнання, закріплене за співробітником.
3. Employee обирає категорію, пріоритет і за потреби обладнання, описує проблему (заголовок і опис) та подає заявку.
4. System перевіряє, що заголовок і опис не порожні, категорія та пріоритет існують, обладнання закріплене за співробітником і для цього обладнання немає відкритої заявки.
5. System зберігає заявку зі статусом New.
6. System повідомляє електронною поштою інженерів підтримки, які спеціалізуються на цій категорії.
7. System показує співробітнику номер заявки та її статус.

**Extensions**

- **4a.** Заголовок чи опис порожній, або категорії чи пріоритету не існує: System відхиляє заявку й пояснює, що виправити. The use case continues at step 3.
- **4b.** Обладнання не закріплене за співробітником: System відхиляє заявку й повідомляє причину. The use case continues at step 3.
- **4c.** Для цього обладнання вже є відкрита заявка: System не створює нової та показує наявну. The use case ends.
- **6a.** Лист зараз неможливо надіслати: System зберігає заявку й надсилає лист пізніше. The use case continues at step 7.

**Words used above.** *Open ticket* — заявка у стані New, InProgress або Resolved. *Equipment* — одиниця техніки з інвентарним номером, закріплена за співробітником. Заявка про доступ чи мережу може не мати обладнання.
