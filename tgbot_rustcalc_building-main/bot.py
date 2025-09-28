# -*- coding: utf-8 -*-
import asyncio
import datetime
import logging
import threading
import time

import concurrent.futures as pool
from aiogram import executor
from aiogram import Bot, Dispatcher, types
from aiogram.contrib.fsm_storage.memory import MemoryStorage
from aiogram.contrib.middlewares.logging import LoggingMiddleware


import logger
import cmd
import config
import constant

from utils.throttling import ThrottlingMiddleware
from utils import notify_admins, database


log = logging.getLogger('main')
async def set_default_commands(dp):
    await dp.bot.set_my_commands(
        [
            types.BotCommand("start", "Информация о боте"),
        ]
    )


async def on_startup(dispatcher: Dispatcher):
    # Устанавливаем дефолтные команды
    await set_default_commands(dispatcher)

    # Уведомляет про запуск
    await notify_admins.notify(bot, f"Бот запущен. v.{constant.version}")
    log.info(f'Бот запущен v.{constant.version} : @{(await dispatcher.bot.get_me())["username"]}')




async def on_shutdown(dp):
    log.warning('Бот останавливается...')
    """
    То что происходит после остановки бота

    :param dp: 
    :return: 
    """
    await dp.storage.close()
    await dp.storage.wait_closed()
    await dp.bot.session.close()
    log.warning('Бот остановлен')

async def notification(bot: Bot):
    log.info("Запущен мониторинг уведомлений!")
    while True:
        #await bot.send_message(837681107, '123')
        all_notifications = database.get_all_notifications()
        for i in all_notifications:
            tg_id = i[0]
            message_body = i[1]
            dt = datetime.datetime.fromtimestamp(float(i[2]))

            if (dt - datetime.datetime.now()).total_seconds() <= 300:
                log.info(f"Отправляю уведомление для {tg_id}")
                try:
                    await bot.send_message(tg_id, message_body)
                except:
                    log.exception("ошибка отправки уведомления")

                database.del_notification(tg_id, i[2])



        await asyncio.sleep(30)



if __name__ == '__main__':
    PoolExecutor = pool.ThreadPoolExecutor()
    bot = Bot(token=config.bot_token, timeout=300)
    storage = MemoryStorage()
    dp = Dispatcher(bot, storage=storage)
    dp.middleware.setup(LoggingMiddleware('main'))
    dp.middleware.setup(ThrottlingMiddleware())

    cmd.setup(dp)
    cmd.start.setup(dp)
    cmd.calc.setup(dp)

    dp['poolexecuter'] = PoolExecutor
    loop = asyncio.get_event_loop()
    loop.create_task(notification(bot))
    executor.start_polling(dp, skip_updates=True, fast=False, on_startup=on_startup)




