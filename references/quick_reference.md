# 股票投资知识库 — 快速参考手册

## 各理论适用场景速查

| 场景 | 首选理论 | 辅助理论 |
|------|----------|----------|
| 判断大盘牛熊 | 道氏理论 | 波浪理论 |
| 精确买卖点定位 | 缠论三类买卖点 | 波浪第3浪 |
| 图表形态识别 | 股市趋势技术分析 | 道氏原则 |
| A股短线操作 | 龙头股战法 | 超短打板心法 |
| 系统趋势转变判断 | Sperandeo 1-2-3 | 缠论背驰 |
| 仓位管理 | 2%风险法则 | 金字塔加仓 |
| 选股筛选 | Python量化 | 通达信公式 |
| 预测目标位 | 斐波那契+波浪 | 支撑阻力位 |
| 心理状态检查 | 行为金融10偏差 | Livermore心得 |

## 常用公式

### 仓位计算（2%法则）
```
最大亏损额 = 总资金 × 2%
仓位股数 = 最大亏损额 / (买入价 - 止损价)
```

### 斐波那契目标位
```
上涨目标 = 低点 + (波段高点 - 低点) × 1.618
调整目标 = 高点 - (高点 - 低点) × 0.382 / 0.5 / 0.618
```

### 盈亏比验证
```
期望收益 = 胜率 × 平均盈利 - (1-胜率) × 平均亏损
当期望收益 > 0 时，该系统具有正期望值
```

## 技术指标快速计算（Python）

```python
import pandas as pd

# MACD
def macd(close, fast=12, slow=26, signal=9):
    ema_f = close.ewm(span=fast).mean()
    ema_s = close.ewm(span=slow).mean()
    dif = ema_f - ema_s
    dea = dif.ewm(span=signal).mean()
    return dif, dea, (dif - dea) * 2

# KDJ
def kdj(high, low, close, n=9):
    low_n = low.rolling(n).min()
    high_n = high.rolling(n).max()
    rsv = (close - low_n) / (high_n - low_n + 1e-10) * 100
    K = rsv.ewm(com=2).mean()
    D = K.ewm(com=2).mean()
    return K, D, 3*K - 2*D

# RSI
def rsi(close, n=14):
    delta = close.diff()
    gain = delta.clip(lower=0).rolling(n).mean()
    loss = (-delta.clip(upper=0)).rolling(n).mean()
    rs = gain / (loss + 1e-10)
    return 100 - 100 / (1 + rs)

# 布林带
def boll(close, n=20, k=2):
    mid = close.rolling(n).mean()
    std = close.rolling(n).std()
    return mid + k*std, mid, mid - k*std

# 缠论：处理包含关系（简版）
def merge_candles(df):
    """处理K线包含关系，返回处理后的DataFrame"""
    result = []
    trend = 1  # 1=上升,-1=下降
    
    for i, row in df.iterrows():
        if not result:
            result.append(row.copy())
            continue
        
        prev = result[-1]
        cur_high, cur_low = row['high'], row['low']
        prev_high, prev_low = prev['high'], prev['low']
        
        # 包含关系判断
        if (cur_high <= prev_high and cur_low >= prev_low) or \
           (cur_high >= prev_high and cur_low <= prev_low):
            # 合并：根据趋势取高/低
            if trend == 1:  # 上升，取最高/高
                prev['high'] = max(cur_high, prev_high)
                prev['low'] = max(cur_low, prev_low)
            else:  # 下降，取最低/低
                prev['high'] = min(cur_high, prev_high)
                prev['low'] = min(cur_low, prev_low)
            result[-1] = prev
        else:
            trend = 1 if cur_high > prev_high else -1
            result.append(row.copy())
    
    return pd.DataFrame(result)
```

## 实战心理检查清单

交易前：
- [ ] 是否有明确的买入理由（技术+逻辑）？
- [ ] 止损位在哪里？是否承受得起这个亏损？
- [ ] 仓位是否超过2%风险限制？
- [ ] 是否有过度自信的情绪？
- [ ] 是否在追涨或追热点（羊群效应）？

持仓中：
- [ ] 是否因亏损而焦虑，想破坏止损？
- [ ] 是否有"回本再卖"的念头（处置效应）？
- [ ] 是否锁定了盈利目标还是随意扩大？

交易后：
- [ ] 复盘：为什么买？为什么卖？结果如何？
- [ ] 记录到交易日志
- [ ] 是否有可改进的地方？
