def run_backtest(df):
    print("\n📊 Running SNIPER BACKTEST (Final Clean Version)...")

    balance = 1000
    risk_per_trade = 0.02

    wins = 0
    losses = 0
    total_trades = 0

    equity_peak = balance
    max_drawdown = 0

    last_trade_index = -10
    max_hold = 10

    for i in range(50, len(df) - 1):

        row = df.iloc[i]
        prev = df.iloc[i - 1]
        prev2 = df.iloc[i - 2]

        # =========================
        # AVOID OVERTRADING
        # =========================
        if i - last_trade_index < 2:
            continue

        # =========================
        # TREND STRENGTH
        # =========================
        strong_trend = abs(row['ma_10'] - row['ma_50']) > 5

        # =========================
        # TREND MOMENTUM
        # =========================
        ma_slope = row['ma_10'] - prev['ma_10']
        strong_uptrend = ma_slope > 0.5
        strong_downtrend = ma_slope < -0.5

        # =========================
        # CANDLE MOMENTUM
        # =========================
        body_size = abs(row['close'] - row['open'])
        candle_range = row['high'] - row['low']
        strong_body = body_size > (0.55 * candle_range)

        # =========================
        # BUY CONDITION
        # =========================
        buy_condition = (
            (row['trend'] == 1) and
            strong_uptrend and
            strong_trend and
            (row['close'] <= row['support'] * 1.025) and
            (row['close'] > df.iloc[i - 1]['close']) and
            
            
            (
                row['hammer'] or
                row['morning_star'] or
                row['strong_bull']
            )
        )

        # =========================
        # SELL CONDITION
        # =========================
        sell_condition = (
            (row['trend'] == -1) and
            strong_downtrend and
            strong_trend and
            (row['close'] >= row['resistance'] * 0.975) and
            (row['close'] < df.iloc[i - 1]['close']) and
            
            
            (
                row['shooting_star'] or
                row['evening_star'] or
                row['strong_bear']
            )
        )

        if not buy_condition and not sell_condition:
            continue

        # =========================
        # ENTER TRADE
        # =========================
        entry = df.iloc[i + 1]['open']
        risk_amount = balance * risk_per_trade

        trade_open = True
        j = i + 1

        # =========================
        # BUY TRADE
        # =========================
        if buy_condition:
            sl = entry - 70
            tp = entry + 120
            partial_tp = entry + 40

            partial_taken = False

            while trade_open and j < len(df) and (j - i) <= max_hold:
                candle = df.iloc[j]

                # STOP LOSS
                if candle['low'] <= sl:
                    if partial_taken:
                        wins += 1
                    else:
                        balance -= risk_amount
                        losses += 1
                    trade_open = False

                # PARTIAL TP
                elif candle['high'] >= partial_tp and not partial_taken:
                    balance += risk_amount
                    partial_taken = True
                    wins += 1

                # TRAILING STOP
                if partial_taken:
                    sl = max(sl, candle['close'] - 40)

                # FINAL TP
                elif candle['high'] >= tp:
                    balance += risk_amount
                    wins += 1
                    trade_open = False

                j += 1

        # =========================
        # SELL TRADE
        # =========================
        elif sell_condition:
            sl = entry + 70
            tp = entry - 120
            partial_tp = entry - 40

            partial_taken = False

            while trade_open and j < len(df) and (j - i) <= max_hold:
                candle = df.iloc[j]

                # STOP LOSS
                if candle['high'] >= sl:
                    if partial_taken:
                        wins += 1
                    else:
                        balance -= risk_amount
                        losses += 1
                    trade_open = False

                # PARTIAL TP
                elif candle['low'] <= partial_tp and not partial_taken:
                    balance += risk_amount
                    partial_taken = True

                # TRAILING STOP
                if partial_taken:
                    sl = min(sl, candle['close'] + 40)

                # FINAL TP
                elif candle['low'] <= tp:
                    balance += risk_amount
                    wins += 1
                    trade_open = False

                j += 1

        total_trades += 1
        last_trade_index = i

        if balance > equity_peak:
            equity_peak = balance

        drawdown = (equity_peak - balance) / equity_peak
        if drawdown > max_drawdown:
            max_drawdown = drawdown

    win_rate = (wins / total_trades * 100) if total_trades > 0 else 0

    print(f"💰 Final Balance: {balance:.2f}")
    print(f"📊 Total Trades: {total_trades}")
    print(f"✅ Wins: {wins}")
    print(f"❌ Losses: {losses}")
    print(f"🏆 Win Rate: {win_rate:.2f}%")
    print(f"📉 Max Drawdown: {max_drawdown * 100:.2f}%")