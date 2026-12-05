import pandas as pd
import nhanes as nh

def main():
    path = nh.KOK / "veri" / "dis2" / "off_katki_oran.parquet"
    if not path.exists():
        print(f"File not found: {path}")
        return
        
    df = pd.read_parquet(path)
    print("=" * 60)
    print("EMÜLGATÖR VE KATKI MADDELERİ ÜLKE KARŞILAŞTIRMASI (Her 1000 üründe)")
    print("=" * 60)
    
    # Let's pivot or just display the data nicely
    print(df.to_string())

if __name__ == "__main__":
    main()
