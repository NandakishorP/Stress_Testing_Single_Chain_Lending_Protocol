1. when there is no limitation of user behaviour utilization spiked with time and hitting the 1 even with spiked interest.

2. when the borrow step was reduced the spike in utilization and the interest rate slowed down and it took more time to reach the 1 utilization.

3. when the tolerance is updated to dynamic tolerance to adjust to the user behaviour the interest spike was more random and then the user rise was nor linear. the utilization ratio growth was higher initally and then started to settle down around kink from 5 jump to jump in 3 points, and interest rate was initially rising linear but started jumping two steps when the utilization increases.

4. when borrow step was given a freedom in range of 500-5000 it hit the uitlization at the very inital stage on day 5 and stopped.

but when its hard capped to 1000 instead of 5000, it took 17 days to reach there, same pattern inital slow interest rate increase and then suddden spike of interest rate

without time based penalitites rational borrowing exhausts liquidity

a utilzation based liquidation risk with no personal downside is meaningless
with a personal downside the users pay just enough to stay safe in the system but utilizing the maximum safe amount possible to borrow, this benifits the borrowers to avoid the liquidation risk and still play with the constrains of the system

so the equilibrim is the highest utilization that avoids forced loss.

next-step:

right now liquidation is a threat but its not happening, so adding a liquidation agent that acts to solve this.

after implementing the liquidation agents now utilization function between the 0.3 and 0.45 than the stabilization arund 0.5, 
liquidators stabilize solvancy but destabilizes utilization
this is why protocols tries to smooth liquidations and use partial close factors

next-step: implementing liquidation penality

findings:
1.liquidation only changes how the risk is resolved, it don't change the risk borrower want to take, higher liquidatino penalty makes the borrower more conservative.

the band of utilization is mainly dicated by the user behaviour and the aggresivness of the market

next-step: implement time based minimum repayment.

findings:

1.time based repaymet converts discrete punishment to continious friction.

2. minimum repayment doesnot increase the utilization band, it remove infinite stalling and reduce regime switching

3. volatility and max utilization dropped a bit but average and minimum utilization barely moved

next-step: implement oracle based pricingg

findings:

1. oracle health logic can draw the utilization down(high divergence)

2. Severe oracle shock permenently reduce utilization.

3. Low utilization after shock is expected, healthy and honest.

next-step: implement liquidator constrains and competition.

findings:

1. 