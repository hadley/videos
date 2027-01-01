# Cupcakes (for-loops vs map/lapply)

You've probably heard someone tell you that `for` loops are bad and you're a bad person for using `for` loops. This is absolutely not true. But there are some advantages to taking the next step beyond `for` loops and learning these techniques of functional programming, which is, instead of you writing the `for` loop every single time, you're going to use a function that does the `for` loop for you.

In some sense, this is all about being lazy. Instead of you doing the work, rely on the work that someone else has done. I'm going to try and illustrate these ideas using some cupcake recipes as motivation.

Here is a cupcake recipe. This is a real cupcake recipe from the Hummingbird Bakery Cookbook. How many of you know about the Hummingbird Bakery? It's a fairly famous bakery here. How many of you have made a cupcake in your lives?

Cool. If you've ever made a cupcake before and you read this recipe, you'll notice it's quite explicit. Put the flour, sugar, baking powder, salt, and butter in a free-standing electric mixer with a paddle attachment and beat on slow speed until you get a sandy consistency and everything is combined.

Or my favorite instruction here is, continue mixing for a couple more minutes until the batter is smooth, but do not overmix. Worst advice ever. Don't overmix. You can take that as given. Don't undermix it either. Don't overbake your cookies.

This is great the first time you've made cupcakes. It's very explicit. It spells everything out in detail. But now imagine you've mastered vanilla cupcakes and you want to go on to make chocolate cupcakes.

What is the difference between a vanilla cupcake and a chocolate cupcake? If I switch back and forth, you might notice it's that you put cocoa in a chocolate cupcake. You can imagine this is like a 100-page cookbook that tells you how to make cupcakes, and every page repeats this information and changes a few small things.

This is important because now that you've mastered vanilla cupcakes and chocolate cupcakes, maybe you want to go on to invent your own cupcake recipe. It's really useful to be able to easily see what are the parameters that are the same and what are the parameters that are different, but it's hard to follow because there's so much text here.

## Refactoring a cupcake recipe

What I'm going to do is I'm going to refactor this recipe. I'm going to rewrite it as if I was rewriting a function to be easier to understand.

One unfortunate story about this cookbook: my friend in New Zealand recommended it. She said this is a really great cookbook. Then I bought it and made some cupcakes from it, and they turned out terribly. I complained to her and I said this is a terrible cookbook.

But it turns out, unfortunately, I bought the American version, which uses these ridiculous, like, a scant three-quarters of a cup of sugar instead of reasonable weights and metric measures. The first thing I'm going to do with this recipe is I'm going to convert it to reasonable units.

The next thing I'm going to do is I'm going to rely on some domain knowledge. I'm going to assume that you've made some cupcakes before or you've done some baking before, and I can reduce the recipe to this. Mix these things together until sandy and then beat them in with the wet ingredients.

This amusing historical anecdote is that when I was a kid growing up, I did quite a lot of baking with my mom, and her recipes always really annoyed me because they're just a list of ingredients and they would say, bake, hot oven, 10 minutes. There were never any instructions. It was just assumed that you would know based on the ingredients what to do with it.

At that time that really frustrated me. I rewrote all of these recipes with very explicit instructions about what to do. And now I'm rewriting recipes in the opposite direction.

There's one other thing we can do here that's going to make it easier to generalize. I'm going to use some variables and say beat the dry ingredients together and then mix the wet ingredients. Now that I've done that, I can put multiple recipes on a single page.

This is useful because we can now see precisely what is the difference between a vanilla cupcake and a chocolate cupcake. And it's not that you add cocoa. It's that you substitute flour for cocoa.

This is useful because now if you made this cupcake and it wasn't chocolaty enough, it's obvious what to do. You put more cocoa in instead of flour. Or if it was too chocolaty, you'd put more flour and less cocoa.

Now that we've done that, the next step is to start thinking about these recipes as data. I can now put them in a data frame and I can fit even more recipes on a page. I've now added a recipe for lemon cupcakes.

What's the difference between a lemon cupcake and a vanilla cupcake? Instead of adding vanilla, you add some lemon zest. This is important because if you want to go on and generalize to create new types of cupcake recipes, now you can see what's the same, what's normally the same, and what's different.

Here's another recipe: red velvet cupcakes. You can see immediately that these are a little different. They have more flour, they have no baking powder, they have more sugar, and they have more butter. Right away you know this is going to make a bigger mixture, but it's probably not going to rise as much.

There's still one egg, because eggs come in integer quantities. Although interestingly, if you get into baking, the integer number of eggs is not accurate enough, and it's even better to weigh out, like, 40 g of egg, which I assure you is quite frustrating.

## The three parts of a for loop

What's this got to do with programming? Here are a couple of for loops, and I want you to look at them for a couple of seconds and see if you can figure out what they do. What's the same between these for loops and what's different?

There's three parts to every for loop. Your for loop should always start by allocating space for the output.

Here I'm going to make a vector of doubles that has one element for each column in the `mtcars` data set. It's the first part. You always want to do this or your for loops are going to be terribly slow if you have to grow the output at every iteration.

Then we're going to iterate. We're going to say for i over `seq_along`—how many of you have heard of `seq_along` before? Let's quickly demonstrate `seq_along`.

Say we've got one, two, three. It gives me a sequence of integers of the same length. It's like this.

What happens if I have two elements in this vector? I get the numbers one to two. What happens if I have one element in this vector? What should happen if I have a vector with no elements in it?

I should get no integers, and that's what I get with `seq_along`. I get an integer of length zero. But if I use `1:length(x)`, R is going to helpfully count back from one to zero.

Normally you don't deliberately use zero-length vectors in your code, but you want to protect against accidentally using them because that's not going to give you an informative error message. You're going to get this weird error message somewhere later down the line that you're going to have no idea what's caused it. `seq_along` is a little protection.

We've got the output, we've got what we're looping along, and then we've got the operation: extract the i-th column of `mtcars`, compute the mean, and then save it in the i-th element of this vector. What's the difference between this for loop and that for loop? We're computing the mean in this one and the median in that one.

## From loops to map

The problem with for loops is that they tend to emphasize the objects that you're working with, whereas what's important is the action. This is the critical difference between these two for loops, but it's hard to see it because, like, 5% of the total characters I typed is what's different. It's hard to see what's different if there's a lot of things that stay the same.

What I think you should do instead, or what you should learn to do over time, is use a function that wraps up that for loop. I'm going to show you the functions from the purrr package. These have many analogs in base R, but the functions in purrr are more consistent and have a few shortcuts that tend to help you out. This code does exactly the same thing.

We're going to take each element of `mtcars`, we're going to apply the mean to it, and we expect that the output is going to go into a double vector. Indeed, if we look at the code for that `map_dbl` function, this is exactly what we see. We see exactly that same code we used before, but instead of using a specific function like `mean` or `median`, that's now an argument to the function. In R, functions can take other functions as arguments, and this allows us to write not a specific for loop, but a generic for loop.

This is somewhat of a convenient lie. The source code to `map_dbl` doesn't look like this because, for various not really important reasons, I've decided to write it in C rather than in R, but this is what it's doing behind the scenes. It's still doing the same thing. It creates a space for the output, iterates over each thing in the input, calls the function on it and saves it in the output, and then returns it.

There are lots of other functions. If we've got a function that returns doubles, you might imagine we also have a function that returns integers. We have a function for characters and for logicals. Then the most generic form of all is `map`, which returns a list. This is the most general because anything in R can go inside a list.

Those functions have all varied in their outputs. These functions can also vary in their inputs. For example, `map2`, instead of taking a single vector `x`, takes vectors `x` and `y` and loops through those in parallel. It calls `f` with the i-th item in `x` and the i-th value in `y`. You can imagine `map3` and `map4` and so on, which don't exist because there's a more general form called `pmap`, short for parallel map.

If you go back to the cupcakes analogy, we start thinking about recipes as data. In R, you can even think about functions as data. Here I've put the list of functions I want to apply in a list, and I can use some pretty terse purrr code to, for each of these functions, compute it for each element in this data frame.

Moving up higher and higher along this tower of abstraction, and maybe you'll never get to this point, but still, this idea that you can write a function that wraps up a common pattern of for loop is a really powerful idea.
