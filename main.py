from settings import gameSettings
from core.game_engine import gameEngine

DEBUG = True

settings = gameSettings(DEBUG)
engine = gameEngine(settings)