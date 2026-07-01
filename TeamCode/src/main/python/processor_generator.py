import csv

def angle_at_time(t):
    """计算 t 秒时的转盘角度（度），周期 18 秒，范围 -45 ~ +45"""
    period = 18.0
    t_mod = t % period
    if t_mod <= 9.0:
        return -45.0 + 10.0 * t_mod
    else:
        return 45.0 - 10.0 * (t_mod - 9.0)

def map_frequency(freq):
    """将频率从 [0, 800] 线性映射到 [0.1, 0.4]"""
    if freq <= 0.0:
        return 0.1
    if freq >= 800.0:
        return 0.4
    return 0.1 + (freq / 800.0) * 0.3

def format_double_array(values, name, precision=6):
    """生成 Java 数组声明的字符串"""
    formatted = ', '.join(f'{v:.{precision}f}' for v in values)
    return f'public static double[] {name} = new double[]{{{formatted}}};'

# ====== 配置 ======
input_file = 'HHZS_1min_Notes插值.csv'
output_csv = 'HHZS_1min_Notes插值_processed.csv'
output_txt = 'arrays_for_hood_and_turret.txt'

# ====== 读取并处理数据 ======
times = []
freqs = []
notes = []
turret_angles = []
hood_angles = []

with open(input_file, 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    for row in reader:
        if len(row) < 3:
            continue
        time_str = row[0].strip()
        freq_str = row[1].strip()
        note_str = row[2].strip()
        if not time_str or not freq_str:
            continue
        
        t = float(time_str)
        freq = float(freq_str)
        
        # 约束频率到 [0, 800]
        if freq > 800.0:
            freq = 800.0
        elif freq < 0.0:
            freq = 0.0
        
        angle = angle_at_time(t)
        mapped = map_frequency(freq)
        
        times.append(t)
        freqs.append(freq)
        notes.append(note_str)
        turret_angles.append(angle)
        hood_angles.append(mapped)

# ====== 写入新 CSV（五列） ======
with open(output_csv, 'w', newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    # 可选写表头（为了预览清晰，添加表头）
    writer.writerow(['Time(s)', 'Frequency(Hz)', 'Note', 'Turret_Angle(deg)', 'Hood_Angle(0.1~0.4)'])
    for i in range(len(times)):
        writer.writerow([
            round(times[i], 6),
            round(freqs[i], 4),
            notes[i],
            round(turret_angles[i], 2),
            round(hood_angles[i], 4)
        ])

# ====== 生成 Java 数组声明并写入 TXT ======
java_arrays = []
java_arrays.append(format_double_array(times, 'time', 6))
java_arrays.append(format_double_array(freqs, 'freq', 4))
java_arrays.append(format_double_array(turret_angles, 'turret_angles', 2))
java_arrays.append(format_double_array(hood_angles, 'hood_angles', 4))

with open(output_txt, 'w', encoding='utf-8') as f:
    f.write('\n\n'.join(java_arrays))

# ====== 控制台预览 ======
print(f"✅ 处理完成！共 {len(times)} 行数据。")
print(f"📄 新 CSV 已保存至：{output_csv}")
print(f"📝 数组声明已保存至：{output_txt}")
print("\n--- 新 CSV 前 5 行预览（含表头） ---")
with open(output_csv, 'r', encoding='utf-8-sig') as f:
    lines = f.readlines()
    for line in lines[:6]:   # 表头+前5行
        print(line.strip())
print("... (余下数据请打开 CSV 查看)")
