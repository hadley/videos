# Tidy evaluation in 5 mins

## R code is a tree

Hi, I'm Hadley Wickham, and in the next five minutes, I'm going to give you the five big ideas behind tidy evaluation. The first big idea is that R code is a tree. Every expression in R has a hierarchical structure, which we can visualize using some simple conventions.

Here I'm going to use an orange square to represent a function call. The first child of that call is the name of the function, and then the other children are its arguments. This tree represents a call to a function `f` with arguments `x`, the letter `y`, and the number `1`.

![For f(x, "y", 1), an orange call node points to four children: the function name f, followed by x, "y", and 1.](images/00029.jpg)

A tree for a simple function call.

No matter how complicated R code gets, we can always express it in this way. The tree gets deeper and deeper and deeper. You might wonder, what about expressions like this? It doesn't look like we've got any function calls here.

![In f(g(x), "y", 1), the first argument is another call node, which branches to g and x.](images/00042.jpg)

A nested call adds a level to the tree.

![The tree for y <- x * 10 has children <-, y, and a multiplication call. The multiplication node branches to *, x, and 10.](images/00048.jpg)

A tree for an assignment expression.

But R has a surprising property: every R expression can be written in the so-called prefix form, where the name of the function comes before its arguments. Here we have the assignment arrow and the multiplication operator in front of the arguments. No matter what R expression you write, you can always write this as a tree.

![The expression `<-`(y, `*`(x, 10)) is shown as a tree: the assignment call branches to `<-`, y, and a multiplication call, which branches to `*`, x, and 10.](images/00071.jpg)

An R expression in prefix form and as a tree.

## Capture the tree by quoting

The next big idea is that you can capture that tree by quoting that argument. Here I'm going to use two functions from the rlang package, `expr()` and `enexpr()`. `expr()` captures your expressions—the developer of the function's expressions. It always gives you back exactly what you gave it. The other paired function is `enexpr()`, which is going to quote the user's expression. It's going to capture what the user passed to your function.

![A function using expr(z) returns z when called with a + b. A function using enexpr(z) returns the user-supplied expression x + y.](images/00101.jpg)

Comparing expr() and enexpr().

This allows us to introduce some new vocabulary. We can talk about arguments being evaluated using the usual R rules, or they can be quoted, captured using `expr()` or `enexpr()` or one of the related functions from base R. These quoting functions are used throughout the tidyverse, in particular because they give us these amazing powers where we can write dplyr code, for example, where we write R code, and then behind the scenes, dbplyr can inspect that tree of code and figure out how to translate it into SQL.

![Blue marks expressions evaluated using usual R rules, such as x + y in mean(). Green marks quoted names evaluated with special rules, including disp and mpg in aes(), ggplot2 in library(), and y on the left of an assignment.](images/00124.jpg)

Evaluated and quoted arguments in R code.

## Unquote to insert an expression

The third big idea is that we can use the opposite of quoting, unquoting, to build up complex trees from smaller fragments. What does this look like? First of all, let's capture this expression `x + y` and save it into a variable, and then let's create some more complex expressions using this. To do so, we're going to use the unquoting operator pronounced bang-bang.

![The code saves `expr(x + y)` as `xy`, then uses `expr(!!xy + z)`. A callout identifies `!!` as unquote, pronounced “bang-bang.”](images/00155.jpg)

Building an expression with unquoting.

Here we have `expr(!!x + y)`. That is going to generate the expression `x + y + z`. What happens if we do `1 / !!(x + y)`? Because we're manipulating trees here, we're going to get the correct expression `1 / (x + y)`, not `1 / x + y`.

![The tree for `expr(f(!!x, y))` has a dashed placeholder between `f` and `y`. Below it, the tree for `x <- expr(a + b)` branches to `+`, `a`, and `b`.](images/00183.jpg)

Two expression trees before unquoting.

How does this work? Let's take a very simple example. Here I'm going to define this expression `x`, which is `a + b`, and then I'm going to unquote it into this call to `f`. All we're doing is merging those two trees together, making a complex tree from two simpler pieces.

## Wrap a function that quotes its arguments

The fourth big idea is if you want to wrap a function that quotes one or more of its arguments, you need to quote one or more of your arguments, and then you need to unquote them. This gives us a simple but powerful pattern if we want to wrap around any functions in the tidyverse.

![Both functions capture arguments with enexpr() and unquote them with !!: one inserts x and y into aes(), while the other inserts a variable into mean() and sd().](images/00213.jpg)

Two tidyverse wrapper functions.

For example, if you want to create a scatter plot using the development version of ggplot2, here I'm going to supply a data frame, an `x` variable, and a `y` variable. I quote the `x` variable and the `y` variable using `enexpr()`, and then I unquote them in the call to `aes()`.

Similarly, if I want to create my own `summarise()` function which computes the mean and standard deviation of whatever variable I call it with, I quote that variable using `enexpr()`, and then I use unquoting when I call the function that uses quoting. Here, because unquoting works with trees, I can insert that variable name at any point in the call.

## Quosures capture expressions and environments

Unfortunately, this doesn't quite work because one thing I haven't talked about is the environment in which those expressions are evaluated. This is important when you start to mingle variables from a data frame like `x` and variables from the environment like `y`. Here, when you evaluate this, you would hope that we use the definition of `n` defined here, `100`, but it does not. It's going to use the definition of `n` from up here in the incorrect environment.

![A slide reads “This quite doesn’t work!”, with “quite” inserted in red.](images/00259.jpg)

A caveat about the wrapper pattern.

![my_mutate() sets n to 10 and captures its argument with enexpr(); outside the function, n is 100. The call uses x + n, but the displayed output shows x as 1.00 and y as 10.](images/00265.jpg)

An expression evaluated in the wrong environment.

To fix that, we need to learn one new idea, the idea of a quosure, which is a portmanteau of closure and quotation, which captures both the expression and the environment in which it should be evaluated. If I change my `mutate()` function from using `enexpr()` to using `enquo()`, I now get the correct result. It now uses `n` from the global environment, not from the function, not from the environment inside the function.

Five big ideas if you want to understand tidy evaluation. First of all, all R code is a tree, no matter how complex or what type of R code you write. You can capture that tree by quoting an argument or more than one argument. You can use unquoting to build up complex trees from smaller fragments.

If you want to wrap a function that quotes one or more of the arguments, you need to quote your arguments and then you need to unquote them when you pass them along. Finally, to make that work 100% correctly, rather than capturing an expression, you need to capture a quosure, which is a combination of an expression and its environment.
