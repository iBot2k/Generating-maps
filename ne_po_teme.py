import numpy as np
import matplotlib.pyplot as plt
from perlin_noise import PerlinNoise
from scipy.spatial import Voronoi
import tkinter as tk #Библиотека для создания интерфейса
from tkinter import filedialog
import pandas as pd #Библиотека для работы с DataFrame
import matplotlib.pyplot as plt #Библиотека для создания графиков
import os #Библиотека для  работы с файловой системой
import subprocess #Библиотека для взаидействия с системой
from openpyxl import load_workbook #Библиотека для работы с EXCEL
import math #Библиотека для написания сложных формул
import numpy as np #Библиотека для работы с большими числами


# Шаг 1: Генерация диаграммы Вороного для биомов
def generate_voronoi_biomes(width, height, num_points):
    points = np.random.rand(num_points, 2) * [width, height]
    vor = Voronoi(points)
    biomes = np.zeros((width, height))

    for i in range(width):
        for j in range(height):
            distances = np.linalg.norm(points - [i, j], axis=1)
            closest_point = np.argmin(distances)
            biomes[i, j] = closest_point

    return biomes, points

# Шаг 2: Генерация шума Перлина
def generate_perlin_noise(width, height, scale, octaves):
    noise = PerlinNoise(octaves=octaves)
    noise_map = np.zeros((width, height))

    for i in range(width):
        for j in range(height):
            noise_map[i, j] = noise([i / scale, j / scale])

    # Нормализация в диапазон [0, 1]
    noise_map = (noise_map - np.min(noise_map)) / (np.max(noise_map) - np.min(noise_map))
    return noise_map

# Шаг 3: Объединение биомов и рельефа
def combine_biomes_and_noise(biomes, noise, biome_weight=0.1):
    combined_map = noise.copy()

    for i in range(biomes.shape[0]):
        for j in range(biomes.shape[1]):
            biome_id = biomes[i, j]
            combined_map[i, j] += biome_id * biome_weight  # Добавляем влияние биома

    # Нормализация карты
    combined_map = (combined_map - np.min(combined_map)) / (np.max(combined_map) - np.min(combined_map))
    return combined_map

# Шаг 4: Визуализация
width, height = 200, 200
num_points = 10
scale = 50
octaves = 4

# Генерация биомов и шума
biomes, points = generate_voronoi_biomes(width, height, num_points)
noise = generate_perlin_noise(width, height, scale, octaves)
combined_map = combine_biomes_and_noise(biomes, noise)

# Визуализация результатов
fig, axs = plt.subplots(1, 3, figsize=(18, 6))
axs[0].imshow(biomes, cmap='tab20', interpolation='nearest')
axs[0].set_title("Диаграмма Вороного (биомы)")
axs[1].imshow(noise, cmap='terrain', interpolation='nearest')
axs[1].set_title("Шум Перлина (рельеф)")
axs[2].imshow(combined_map, cmap='terrain', interpolation='nearest')
axs[2].set_title("Объединённая карта")
plt.show()
