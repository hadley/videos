# Cupcakes (for-loops vs map/lapply)

At any point, at any amount of time, you've probably heard someone tell you that for loops are bad and you're a bad person for using for loops. This is absolutely not true. But there are some advantages to kind of taking the next step beyond for loops and learning these techniques of functional programming, which is basically instead of you writing the for loop every single time, you're going to use a function that does the for loop for you.

So in some sense, this is all about being lazy. Instead of you doing the work, rely on the work that someone else has done. And so I'm going to try and illustrate these ideas using some cupcake recipes as motivation.

So here is a cupcake recipe. This is a real cupcake recipe from the Hummingbird Bakery Cookbook. How many of you know about the Hummingbird Bakery? It's a fairly famous bakery here. How many of you have made a cupcake in your lives?

Okay, cool. So if you've ever made a cupcake before and you read this recipe, you'll notice it's quite explicit, right? Put the flour, sugar, baking powder, salt, and butter in a free-standing electric mixer with a paddle attachment and beat on slow speed until you get a sandy consistency and everything is combined, right?

Or my favorite instruction here is, continue mixing for a couple more minutes until the batter is smooth, but do not overmix, right? Worst advice ever. Don't overmix. You can kind of take that as given, right? Don't undermix it either. Don't overbake your cookies.

So this is great the first time you've made cupcakes. It's very, very explicit. It spells everything out in detail. But now imagine you've mastered vanilla cupcakes and you want to go on to make chocolate cupcakes.

So what is the difference between a vanilla cupcake and a chocolate cupcake? And if I kind of switch back and forth, you might notice, well, it's that you put cocoa in a chocolate cupcake. And so you can imagine this is like a 100-page cookbook that tells you how to make cupcakes and every page repeats this information and changes a few small things.

So this is important because now that you've mastered vanilla cupcakes and chocolate cupcakes, maybe you want to go on to invent your own cupcake recipe. It's really useful to kind of be able to easily see what are the parameters that are the same and what are the parameters that are different, but it's hard to follow because there's so much text here.

So what I'm going to do is I'm going to refactor this recipe. I'm going to rewrite it as if I was rewriting a function to be easier to understand.

So one unfortunate story about this cookbook: my friend in New Zealand recommended it. She said this is a really great cookbook. And then I bought it and made some cupcakes from it and they turned out terribly. And I complained to her and I said this is a terrible cookbook.

But it turns out, unfortunately, I bought the American version, which uses these ridiculous, like, a scant three-quarters of a cup of sugar instead of reasonable weights and metric measures. So the first thing I'm going to do with this recipe is I'm going to convert it to reasonable units.

The next thing I'm going to do is I'm going to rely on some domain knowledge. So I'm going to assume that you've made some cupcakes before or you've done some baking before, and I can reduce the recipe to this. So mix these things together until sandy and then beat them in with the wet ingredients.

Now, this amusing historical anecdote is that when I was a kid growing up, I did quite a lot of baking with my mom, and her recipes always really annoyed me because they're just a list of ingredients and they would say, bake, hot oven, 10 minutes. And there were never any instructions. It was just assumed that you would know based on the ingredients what to do with it.

And so at that time that really frustrated me. So I rewrote all of these recipes with very explicit instructions about what to do. And now I'm rewriting recipes in the opposite direction.

So there's one other thing we can do here that's going to make it easier to generalize. I'm going to kind of use some variables and say just beat the dry ingredients together and then mix the wet ingredients. And now that I've done that, I can put multiple recipes on a single page.

And this is useful because we can now see precisely what is the difference between a vanilla cupcake and a chocolate cupcake. And it's not that you add cocoa, right? It's that you substitute flour for cocoa.

So this is useful because now if you made this cupcake and it wasn't chocolaty enough, it's kind of obvious what to do, right? You put more cocoa in instead of flour. Or if it was too chocolaty, you'd put more flour and less cocoa.

And now that we've done that, well, the next kind of step is to start thinking about these recipes as data. So I can now put them in a data frame and I can fit even more recipes on a page. So I've now added a recipe for lemon cupcakes.

So what's the difference between a lemon cupcake and a vanilla cupcake? Well, instead of adding vanilla, you add some lemon zest, right? So this is important because if you want to go on and generalize to create new types of cupcake recipes, now you can kind of see what's the same, what's normally the same, and what's different.

Well, here's another recipe: red velvet cupcakes. You can kind of see immediately that these are a little different, right? They have more flour, they have no baking powder, they have more sugar, and they have more butter. So right away you know this is going to make a bigger mixture, but it's not going to rise as much probably.

Now there's still one egg, right? Because eggs come in integer quantities. Although interestingly, if you really get into baking, the integer number of eggs is not really accurate enough and it's even better to weigh out like 40 g of egg, which I assure you is quite frustrating.

So what's this got to do with programming? Well, here are a couple of for loops, and I want you to just look at them for a couple of seconds and see if you can figure out what they do. What's the same between these for loops and what's different?

Oops. So these for loops. So there's three parts to every for loop. Your for loop should always start by allocating space for the output.

So here I'm going to make a vector of doubles that's one element of this vector for each column in the `mtcars` data set. It's the first part. You always want to do this or your for loops are going to be terribly slow if you have to grow the output at every iteration.

Then we're going to iterate. We're going to say for one over `seq_along`—how many of you have heard of `seq_along` before? So `seq_along`, let's just quickly demonstrate that.

Say we've got one, two, three. We—oops, let's not do that. Let's call it—it just gives me a sequence of integers of the same length. So it's basically like this.

So what happens if I just have two elements in this vector? I get the numbers one to two. What happens if I have one element in this vector? So what should happen if I have a vector with no elements in it?

I should get no integers, right? And that's what I get with `seq_along`. I get an integer of length zero. But if I use `1:length(x)`, R is going to helpfully count back from one to zero.

So normally you don't deliberately use zero-length vectors in your code, but you want to protect against accidentally using it because that's not going to give you an informative error message. You're just going to get this weird error message somewhere later down the line that you're going to have no idea what's caused it. So `seq_along` is just a little protection.

Okay, so we've got the output, we've got what we're looping along, and then we've got the operation: extract the i-th column of `mtcars`, compute the mean, and then save it in the i-th element of this vector. So what's the difference between this for loop and that for loop? Well, we're just computing the mean in this one and the median in that one.

So the problem with for loops is that they kind of tend to emphasize the objects that you're working with, whereas what's actually important is the action, right? This is the critical difference between these two for loops, but it's hard to see it because it's, you know, like 5% of the total characters I typed is what's actually different. So it's hard to see what's different if there's a lot of things that stay the same.

And so what I think you should do instead, or what you should learn to do over time, is use a function that wraps up that for loop. So I'm going to show you the functions from the purrr package. These have many analogs in base R, but the functions in purrr are kind of more consistent and have a few shortcuts that tend to help you out. So this code does exactly the same thing.

We're going to take each element of `mtcars`, we're going to apply the mean to it, and we expect that the output is going to go into a double vector. And so indeed, if we look at the code for that `map_dbl` function, this is exactly what we see. We see exactly that same code we used before, but instead of using a specific function like `mean` or `median`, that's now an argument to the function. So in R, functions can take other functions as arguments, and this allows us to write not a specific for loop, but a generic for loop.

Now this is actually somewhat of a convenient lie. The source code to `map_dbl` doesn't actually look like this because, for various not really important reasons, I've decided to write it in C rather than in R, but basically this is what it's doing behind the scenes. It's still doing the same thing. It creates a space for the output, iterates over each thing in the input, calls the function on it and saves it in the output, and then returns it.

So there are lots of other functions, right? If we've got a function that returns doubles, you might imagine we also have a function that returns integers. We have a function for characters and for logicals. And then the most generic form of all is `map`, which returns a list. This is the most general because anything in R can go inside a list.

Now those functions have all varied in their outputs. These functions can also vary in their inputs. So for example, `map2`, instead of taking a single vector `x`, it takes a vector of `x` and `y` and it loops through those in parallel. Right? So it calls `f` with the i-th item in `x` and the i-th value in `y`. Right? And so you can kind of imagine, like, `map3` and `map4` and so on, which don't exist because there's a more general form called `pmap`, short for parallel map.

And if you kind of go back to the cupcakes analogy, we start thinking about recipes as data. In R, you can even think about functions as data. So here I've put the list of functions I want to apply in a list, and I can use some pretty terse purrr code to basically, for each of these functions, compute it for each element in this data frame.

So now kind of moving up higher and higher along this tower of abstraction and, you know, maybe you'll never get to this point, but still this idea that you can write a function that wraps up a common pattern of for loop is a really, really powerful idea.
