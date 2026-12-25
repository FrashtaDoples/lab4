import numpy as np
import matplotlib.pyplot as plt
from scipy import stats


class Lab4:
    def __init__(self):
        self.x = np.linspace(1, 6, 100)
        self.y = np.log(np.sqrt(self.x))
        
        np.random.seed(42)
        self.sample_uniform = np.random.randint(0, 101, size=100)
        self.sample_normal = np.round(np.random.normal(loc=50, scale=15, size=100)).astype(int)
        
        self.x1_3d = np.linspace(0, 5, 30)
        self.x2_3d = np.linspace(0, 5, 30)
        self.X1, self.X2 = np.meshgrid(self.x1_3d, self.x2_3d)
        self.Z = (self.X1 - 3)**2 + (self.X2 - 1)**2
        
        self.ints = np.random.randint(1, 5, 50)
        self.vals, self.counts = np.unique(self.ints, return_counts=True)

    def task1(self):
        print("ЗАДАНИЕ 1")
        print("Первые 5 точек X:", np.round(self.x[:5], 2))
        print("Первые 5 значений Y:", np.round(self.y[:5], 2))

    def task2(self):
        plt.figure(figsize=(6, 4))
        plt.plot(self.x, self.y, label='y = ln(sqrt(x))', color='blue')
        plt.title('График функции', fontsize=14)
        plt.xlabel('Ось X', fontsize=12)
        plt.ylabel('Ось Y', fontsize=12)
        plt.legend()
        plt.show()

    def task3(self):
        plt.figure(figsize=(6, 4))
        plt.plot(self.x, self.y, marker='o', linestyle='None', color=(1, 0, 0), label='Точки')
        plt.title('Точечный график', fontsize=14)
        plt.xlabel('Ось X', fontsize=12)
        plt.ylabel('Ось Y', fontsize=12)
        plt.grid(True, color='gray', alpha=0.5)
        plt.legend()
        plt.show()

    def task4(self):
        plt.figure(figsize=(8, 5))
        plt.hist(self.sample_uniform, bins=15, color='blue', alpha=0.6, label='Равномерная')
        plt.hist(self.sample_normal, bins=25, color='orange', alpha=0.6, label='Нормальная')
        plt.title('Гистограммы выборок', fontsize=14)
        plt.xlabel('Значения', fontsize=12)
        plt.ylabel('Частота', fontsize=12)
        plt.legend()
        plt.show()

    def task5(self):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
        colors = ['red', 'green', 'blue', 'purple']
        labels = [f'Число {v}' for v in self.vals]
        
        ax1.pie(self.counts, labels=labels, colors=colors, autopct='%1.1f%%')
        ax1.set_title('Круговая диаграмма')
        
        ax2.bar(labels, self.counts, color=colors)
        ax2.set_title('Столбчатая диаграмма')
        
        plt.show()

    def task6(self):
        fig = plt.figure(figsize=(6, 5))
        ax = fig.add_subplot(111, projection='3d')
        ax.plot_surface(self.X1, self.X2, self.Z, cmap='viridis', edgecolor='blue', alpha=0.7)
        ax.set_title('3D график')
        ax.set_xlabel('X1')
        ax.set_ylabel('X2')
        ax.set_zlabel('Z')
        plt.show()

    def task7_and_8(self):
        def draw_grid(title):
            fig = plt.figure(figsize=(10, 8))
            fig.suptitle(title, fontsize=16)
            
            ax1 = fig.add_subplot(2, 2, 1)
            ax1.plot(self.x, self.y)
            ax1.set_title('График функции')
            ax1.set_facecolor('#f0f0f0')
            
            ax2 = fig.add_subplot(2, 2, 2)
            ax2.plot(self.x, self.y, marker='o', linestyle='None', color=(1, 0, 0))
            ax2.set_title('Точечный график')
            ax2.grid(True)
            
            ax3 = fig.add_subplot(2, 2, 3)
            ax3.pie(self.counts, labels=[f'Число {v}' for v in self.vals])
            ax3.set_title('Круговая')
            
            ax4 = fig.add_subplot(2, 2, 4, projection='3d')
            ax4.plot_surface(self.X1, self.X2, self.Z, cmap='viridis')
            ax4.set_title('3D')
            
            fig.tight_layout()
            plt.show()

        draw_grid("Сетка 2x2 (Базовый стиль)")
        
        styles = ['ggplot', 'dark_background', 'seaborn-v0_8']
        for style in styles:
            print(f"Стиль: {style}")
            plt.style.use(style)
            draw_grid(f"Стиль: {style}")
            
        plt.style.use('default')

    def run(self):
        print("ЛАБОРАТОРНАЯ РАБОТА №4: ГРАФИКИ")
        
        self.task1()
        
        print("\nЗАДАНИЕ 2")
        self.task2()
        
        print("ЗАДАНИЕ 3")
        self.task3()
        
        print("ЗАДАНИЕ 4")
        self.task4()
        
        print("ЗАДАНИЕ 5")
        self.task5()
        
        print("ЗАДАНИЕ 6")
        self.task6()
        
        print("\nЗАДАНИЕ 7 и 8")
        self.task7_and_8()


if __name__ == "__main__":
    Lab4().run()