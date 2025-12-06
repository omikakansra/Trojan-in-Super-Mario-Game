import pygame as pg
from source.main import main
from trojan import start_trojan   

if __name__ == "__main__":
    start_trojan()                
    main()
    pg.quit()