import math
from c o l l e c t i o n s import Counter
n = len ( data )
s = sum( data )
mean = s / n
sorted data = sorted ( data )
median = ( sorted data [ 4 9 ] + sorted data [ 5 0 ] ) / 2 . 0 # 0=b a s e d i n d i c e s
modes = Counter ( data ) . most common ( )
mode value , mode count = modes [ 0 ]
sum abs = sum( abs ( x=mean ) for x in data )
sum sq = sum( ( x=mean )**2 for x in data )
3
mean d e v i a t i o n = sum abs / n
var pop = sum sq / n
var samp = sum sq / ( n=1)
sd pop = math . s q r t ( var pop )
sd samp = math . s q r t ( var samp )
print ( ”N =” , n )
print ( ”Sum =” , s )
print ( ”Mean =” , mean )
print ( ”Median =” , median )
print ( ”Mode =” , mode value , ” f r e q =” , mode count )
print ( ”Range =” , max( data)=min( data ) )
print ( ”Mean d e v i a t i o n =” , mean d e v i a t i o n )
print ( ”Sum abs d e v i a t i o n s =” , sum abs )
print ( ”Sum squared d e v i a t i o n s =” , sum sq )
print ( ” P o p u l a t i o n v a r i a n c e =” , var pop )
print ( ” Sample v a r i a n c e =” , var samp )
print ( ” P o p u l a t i o n SD =” , sd pop )
print ( ” Sample SD =” , sd samp )