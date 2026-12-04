"""
Each line of text in the list represents a single barcode. Barcodes consist of an ordered list of any of six colors: red (r), orange (o), 
yellow (y), green (g), blue (b), and violet (v).

However, none of the barcodes are in good condition, and parts of the barcodes can't be read at all; whenever a color can't be determined, 
a question mark (?) is given instead.

For example:

rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????

The barcode ??bg?v?? requires a minimum of four instructions; one way to do this is with bvbg, producing bvbgbvbg.
The barcode ??b????? requires a minimum of one instruction, b, which produces bbbbbbbb.
The fully-illegible barcode ??? can be replaced by sending the printer any instructions, so the minimum number of required instructions 
is one (like, for example, r, which would produce rrr).
So, in this example, the total number of instructions required to produce every barcode is 16 (3 + 2 + 5 + 4 + 1 + 1).

Figure out the fewest number of instructions required to reprint each barcode in the list. What is the total number of required instructions?
"""

