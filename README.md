# fourth-order
**手写Euler方法，改进Euler方法，RK4方法，测试方程的收敛阶**
![log-log 收敛阶图](Week_15/figures/Week_15_three_ways_err_comparison_endpoint_error.png)
## Result
### 三斜率对照表
| 结果   | Euler     | improved_Euler | RK4       |
| ---- | --------- | -------------- | --------- |
| 预期斜率 | 1         | 2              | 4         |
| 实际斜率 | 1.0066735 | 2.0313860      | 4.0338637 |
| 偏差   | +0.7%     | +1.6%          | +0.8%     |
| 七点斜率 | 1.0043271 | 2.0202429      | 4.0222488 |

### 图片
![解对比图1](Week_14/figures/Week_14_solution_comparison_df1.png)
![解对比图2](Week_14/figures/Week_14_solution_comparison_df2.png)
![发散图1](Week_14/figures/Week_14_different_h_comparison_y_df1.png)
![发散图2](Week_14/figures/Week_14_different_h_comparison_absy_df1.png)

## How to Reproduce
### 环境
Python 3.14 + NumPy 2.5 + Matplotlib 3.11
### 步骤
运行 **Week_15/Week_15_Class_2_log-log收敛阶实验与斜率拟合.ipynb**
Restart and Run all cells
*odesolver.py 已随 Week_15 目录提供，无需额外配置*
### 预期输出
**斜率 ≈ 1.007 / 2.031 / 4.034**
### 实验设计
1. 测试方程   选用 y' = -2y   解析解 y = exp(-2t)  初值 y(0) = 1  $t_0= 0$
2. 积分区间   T = 1
3. 步长序列   取m档  $h = 0.5^m$   m的取值为$[2,10]$
4. 误差度量   终点单点误差   E(h) = abs( y(解析) - y(数值) )
5. 拟合区间   m = $[4,8]$  *[2,3]污染渐近区，[9,10]保守设计不拟合, 实测仍在直线上*
6. 预期斜率   Euler法: p = 1  改进Euler法: p = 2  RK4: p = 4
## Conclusion
对 y' = -2y ( y(0) = 1, $t_0 = 0$, T = 1 ) 用手写的Euler方法，改进Euler方法，RK4方法做多步长实验，步长序列 $h = 0.5^m$   m的取值为$[2,10]$，误差度量为终点单点误差，在log-log图上用最小二乘拟合斜率
___
实测斜率分别为 1.0066735， 2.0313860， 4.0338637，与理论全局误差阶 1，2, 4 对照，偏差 +0.7%, +1.6% , +0.8%。验证成立，依据是 RK4实验结果 4.034 落在验收区间 $[3.8,4.2]$，Euler方法 和 改进Euler方法的偏差与理论值 <=1.6%
___
实测值偏高的原因可能为**有限步长下高阶余项未能足够充分小，且log-log图局部斜率 k = p + D·h/(C+D·h)**
七点拟合的斜率是 1.0043271 ， 2.0202429 ，4.0222488， 比五点更加接近理论值。这说明加入更小的步长后偏差缩小，与机制相容。
___
只测了一个常系数线性微分方程，一种误差度量，1个T，结论无法外推到其他问题
