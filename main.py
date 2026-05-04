from src.data_loader import get_gold_data, save_data
from src.features import add_features
from src.backtest import run_backtest


def main():
    print("🚀 SCRIPT IS RUNNING")
    print("📊 Fetching gold data...")

    # =========================
    # LOAD DATA
    # =========================
    df = get_gold_data()

    print(df.head())
    print("Shape:", df.shape)

    # =========================
    # ADD FEATURES
    # =========================
    df = add_features(df)

    print(df[['close', 'ma_10', 'ma_50', 'trend']].tail())

    # =========================
    # RUN BACKTEST
    # =========================
    run_backtest(df)

    # =========================
    # CHECK YESTERDAY SIGNAL
    # =========================
    yesterday = df.iloc[-2]

    print("\n📅 YESTERDAY ANALYSIS:")
    print(yesterday[['close', 'trend', 'support', 'resistance']])

    # =========================
    # SMART SIGNAL LOGIC (FINAL)
    # =========================
    strong_trend = yesterday['trend_strength'] > 50

    # BUY
    buy_condition = (
        (yesterday['trend'] == 1) and
        (strong_trend) and
        (yesterday['close'] <= yesterday['support'] * 1.005) and
        (yesterday['bullish_engulfing'])
    )

    # SELL
    sell_condition = (
        (yesterday['trend'] == -1) and
        (strong_trend) and
        (yesterday['close'] >= yesterday['resistance'] * 0.995) and
        (yesterday['bearish_engulfing'])
    )

    if buy_condition:
        print("📈 STRONG BUY SIGNAL")
    elif sell_condition:
        print("📉 STRONG SELL SIGNAL")
    else:
        print("⏳ NO TRADE (WAIT)")

    # =========================
    # SAVE DATA
    # =========================
    save_data(df)


if __name__ == "__main__":
    main()