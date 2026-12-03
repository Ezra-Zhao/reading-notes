#!/usr/bin/env python3
"""Verify arithmetic claims in piece 13 (Intelligent Investor ch.12, patterns of earnings and price).
Inputs are figures stated in the chapter; script only checks internal arithmetic."""
ok=[]
def check(name, cond):
    ok.append(bool(cond)); print(("PASS" if cond else "FAIL"), name)

# Pattern 1 Kress: earnings nearly flat, price ranges wide
check("Kress 1933-37 price range 47.5/13.5 = 3.52x", abs(47.5/13.5-3.52)<0.01)
check("Kress 1939-45 price range 49.25/19.5 = 2.53x", abs(49.25/19.5-2.53)<0.01)
check("Kress EPS band 1939-45 width 2.25/1.93 = 1.17x only", abs(2.25/1.93-1.166)<0.01)
check("Columbia Carbon 1929 price/EPS 344/8.4 = 41x", abs(344/8.4-40.95)<0.1)
check("Columbia Carbon fall 344 -> 13.5 = -96.1%", abs((344-13.5)/344-0.961)<0.002)
# Pattern 2 GM
check("GM 1925-29 rise 92/13 = 7.08x", abs(92/13-7.08)<0.01)
check("GM 1929-32 fall 92 -> 7.5 = -91.8%", abs((92-7.5)/92-0.918)<0.002)
check("GM 1949 P/E 62/14.64 = 4.23x", abs(62/14.64-4.23)<0.01)
check("GM EPS 1949->1963 33.3/14.64 = 2.27x", abs(33.3/14.64-2.27)<0.01)
# Table 38 three-company comparison
check("Table38 GM 1952 vs 1923: 120/12 = 10x", 120/12==10)
check("Table38 Intertype 1940 dip: 7/24 = 29.2% of 1923", abs(7/24-0.292)<0.002)
check("Table38 Kress 1947 vs 1923: 52/9 = 5.78x", abs(52/9-5.78)<0.01)
# Pattern 3 Brunswick
check("Brunswick old-share equiv 75 x 16 = 1200", 75*16==1200)
check("Brunswick peak-to-1963 fall (75-10)/75 = 86.7% (~87%)", abs((75-10)/75-0.867)<0.002)
check("Brunswick profit swing +45M to -10M = -55M", 45-(-10)==55)
# Textile Finishing Machinery preferred: liquidation total
check("TFM pref liquidation 110+80 = 190, vs 3 = 63.3x", abs((110+80)/3-63.33)<0.05)
check("American pref 1 -> 202 = 202x", 202/1==202)
# Bankers Securities Table 41
check("Bankers 1928 price/book 218/65 = 3.35x", abs(218/65-3.35)<0.01)
check("Bankers 1952 book/price 424/140 = 3.03x", abs(424/140-3.03)<0.01)
check("Bankers hypothetical 893 vs book 424 = 2.11x", abs(893/424-2.11)<0.01)
# Pattern 4 3M Table 42 P/Es recomputed
for yr,eps,hi,pe in [(1929,0.03,0.33,11.0),(1939,0.10,1.25,13.0),(1947,0.23,3.00,13.0),(1952,0.33,8.00,24.5),(1957,0.78,34.00,43.5),(1963,1.73,73.00,42.0)]:
    check(f"3M {yr} P/E {hi}/{eps} ~ {pe}", abs(hi/eps-pe)<0.6)
check("3M net income 1929->1963 9067.8/131.7 = 68.9x", abs(9067.8/131.7-68.86)<0.05)
check("IBM net income 1929->1963 303/6.7 = 45.2x", abs(303/6.7-45.22)<0.05)
# Philip Morris Table 43
check("PM pretax 1929->1939 9140/426 = 21.5x (~20x stated)", abs(9140/426-21.46)<0.05)
# TWA
check("TWA revenue 1937->1963 375/5 = 75x", 375/5==75)
check("TWA 1946-47 losses 23M > 1945 net assets 18M", 23>18)
check("TWA price fall 79 -> 13.5 = -82.9%", abs((79-13.5)/79-0.829)<0.002)
# Coke vs IBM Tables 44/45
check("Coke 1947 high P/E 197/7.59 = 26.0x", abs(197/7.59-25.96)<0.05)
check("IBM 1947 high P/E 32/2.18 = 14.7x (<15)", abs(32/2.18-14.68)<0.05 and 32/2.18<15)
check("Coke 1957 high P/E 115/7.07 = 16.3x", abs(115/7.07-16.27)<0.05)
check("IBM 1957 high P/E 377/7.73 = 48.8x", abs(377/7.73-48.77)<0.05)
check("IBM sales 1947->1957 1000.4/144.5 = 6.92x", abs(1000.4/144.5-6.92)<0.02)
check("Coke EPS fell 1947->1957: 7.07 < 7.59", 7.07<7.59)
check("$1000 outcome ratio IBM/Coke 11800/620 = 19.0x (1:19)", abs(11800/620-19.03)<0.05)
print(f"\n{sum(ok)}/{len(ok)} assertions passed")
assert all(ok)
