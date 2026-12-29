import asyncio
import time

async def telecharger(nom, duree):
    print("Debut",nom)
    await asyncio.sleep(duree)
    print("Fin",nom)

async def  main():
    debut=time.perf_counter()
    await asyncio.gather(
        telecharger("A",2),
        telecharger("B",1),
    )
    print("Duree",round(time.perf_counter()-debut), "s")
    
asyncio.run(main())    
