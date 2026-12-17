"""CLI Python penghitung diskon grosir bertingkat berdasarkan jumlah pembelian."""
import argparse
def diskon_grosir(jumlah,harga_satuan):
    if jumlah>=100: persen=15
    elif jumlah>=50: persen=10
    elif jumlah>=20: persen=5
    else: persen=0
    kotor=jumlah*harga_satuan; potongan=kotor*persen/100
    return persen,potongan,kotor-potongan
def main():
    p=argparse.ArgumentParser(description="Diskon grosir"); p.add_argument("jumlah",type=int); p.add_argument("harga",type=float); a=p.parse_args()
    persen,pot,total=diskon_grosir(a.jumlah,a.harga); print(f"Diskon {persen}%: Rp{pot:,.0f}\nTotal bayar: Rp{total:,.0f}")
if __name__=="__main__": main()
