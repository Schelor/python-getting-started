import time
import asyncio


def crawl_page(url):
    print('crawling {}'.format(url))
    sleep_time = int(url.split('_')[-1])
    time.sleep(sleep_time)
    print('OK {}'.format(url))


def main(urls):
    for url in urls:
        crawl_page(url)


async def crawl_page_async(url):
    print('crawling {}'.format(url))
    sleep_time = int(url.split('_')[-1])
    await asyncio.sleep(sleep_time)
    print('OK {}'.format(url))


async def main_async(urls):
    for url in urls:
        await crawl_page_async(url)



async def crawl_page_task(url):
    print('crawling {}'.format(url))
    sleep_time = int(url.split('_')[-1])
    await asyncio.sleep(sleep_time)
    print('OK {}'.format(url))

async def main_task(urls):
    tasks = [asyncio.create_task(crawl_page_task(url)) for url in urls]
    for task in tasks:
        await task


if __name__ == "__main__":
    start = time.time()  # 记录开始时间
    #main(['url_1', 'url_2', 'url_3', 'url_4'])
    #asyncio.run(main_async(['url_1', 'url_2', 'url_3', 'url_4']))
    asyncio.run(main_task(['url_1', 'url_2', 'url_3', 'url_4']))
    end = time.time()  # 记录结束时间

    print("Total time: {:.2f} s".format(end - start))
