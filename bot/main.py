# запуск бота
from config import bot
import handlers

bot.set_my_commands([
    ("start", "Запуск бота"),
    ("help", "Довідка"),
    ("search", "Пошук фільму")
])

print("Бот запущений! Зупинити: Ctrl+C")
print("kukareku")
bot.infinity_polling()