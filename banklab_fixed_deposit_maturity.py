def fd_maturity(principal, annual_rate, years, compounds=4):
    return principal*(1+annual_rate/compounds)**(compounds*years)
def fd_report(principal, annual_rate, years, tds_pct=10):
    maturity=fd_maturity(principal,annual_rate,years)
    interest=maturity-principal; tds=interest*tds_pct/100
    premature=fd_maturity(principal,max(annual_rate-0.01,0),years/2)
    return maturity,interest,tds,premature
def main():
    maturity,interest,tds,premature=fd_report(200000,0.071,3)
    print(f"FD Rs 2,00,000 @7.1% quarterly compounding, 3 years")
    print(f"Maturity Rs {maturity:,.2f} | interest Rs {interest:,.2f} | illustrative 10% TDS Rs {tds:,.2f}")
    print(f"Premature exit halfway at 1% lower rate: Rs {premature:,.2f}")
    print("TDS rules/thresholds vary; verify current bank and tax rules.")
    assert abs(fd_maturity(100000,0,5)-100000)<1e-9
    assert maturity>200000 and premature<maturity
if __name__=="__main__": main()
