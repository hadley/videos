# Managing many models with R

What I want to talk about today is the culmination of a few years of thinking about the integration of data manipulation, visualization, and modeling in R. How many of you have seen Hans Rosling's talks? If you haven't, your homework for today is to go Google Hans Rosling, watch one of his presentations of data.

Hans Rosling is an absolutely fantastic presenter who talks about data that looks like this. Here on the x-axis, we've got GDP. On the y-axis, we've got life expectancy. Each of these dots is a year. You can see over time what's happening with all the countries in the world.

I'm not going to show you any cool animated graphics like this. I'm going to show you some really boring line graphs. This is by no means a big dataset, right? This is like 1,700 observations in total. But even when you start plotting this much data, you immediately have some problems.

What can you tell from this plot? What are the main takeaway messages? Maybe you can see that generally the pattern is upward. I should mention here, this is just one of these two variables. We've got year on the x-axis, life expectancy on the y-axis, and then each of these lines represents one of 142 countries.

You can see the trend is generally pretty positive. We've got some weird, maybe some lines going the opposite direction down here. This is a really common problem. Even with just a couple of thousand data points, you can't plot them all. You can't see them all.

It turns out that even just to do visualization, doing some modeling is really useful. What we're going to work our way towards is a plot like this. Each of these dots is a country. What I've done is I've fitted a very simple linear model to each country. I've summarized the quality of that model with the R-squared on the x-axis, and then the main parameter of that model, which is the average yearly increase in life expectancy.

When we look at this, you can see that for a lot of these countries, the model fits really well. The R-squared's up around 0.99. But then we've got a whole bunch of countries where this model doesn't fit so well. What do those countries have in common? They're all red. They're all from Africa. We'll see why shortly. Why do those countries not fit this model so well?

I'm going to show you this idea with a very simple dataset. We're going to look at two variables, 1,700 observations. But the neat thing about this approach is that it scales to arbitrarily complex models. You can use it with big data because it's trivially parallelizable. Finally, there are three main ideas, three simple underlying ideas that you can apply in other situations as well.

Each of those three ideas is coupled with a package. The first thing I'm going to talk about is this idea of nested data. This is going to appear a little crazy at first. What we're going to do is make a data frame where one of the columns of that data frame is a list of other data frames. We're going to do that using the tidyr package.

Then we'll talk about functional programming as an alternative to for loops. I'll talk about why a lot of people say for loops are bad. I'll talk about why they're not really that bad, but why you should be learning some other techniques as well as for loops. We'll be looking at that with the purrr package.

Finally, a really powerful idea: whenever you've got a model and you want to visualize it in some way, it's really helpful to turn that model into tidy data. To do that, we're going to use the broom package by David Robinson. These three ideas are going to help us understand this dataset. I think they're pretty simple and they're pretty general and will hopefully help you solve other problems in R.

## Nested data

What is nested data? We've got these 142 countries, and what I want to do is fit a linear model to each of these 142 countries. That's going to be much easier to do if I have 142 data frames. Currently my data looks like this: I've got a variable for the country, a variable for the year, and a variable for the life expectancy. Each of these rows is an observation.

But if I want to fit 142 linear models to this, it's going to be useful to have a different form of that data. That's what I call a nested data frame. We're going to make a data frame that has one column per country, and we're going to have another data frame which is a list of data frames. For example, the first data frame in this list is going to be the data for Afghanistan. The second will be the data for Albania, and so on and so forth.

I'm going to call this a nested data frame, hopefully for an obvious reason, because we've got data frames inside data frames. When I first discovered this, I thought that maybe this might be a sign of madness, putting data frames inside data frames. But I think this turns out to be quite a powerful and useful idea because as well as these data frames, which we have one of per country, we're going to have lots of other things that we have one of per country.

Let's take a look at the code behind this. The data I'm showing you comes from the gapminder package by Jenny Bryan. I've done a little transformation. I've created a new variable called year 1950, which is the number of years since 1950. Can everyone read that code okay? A little bigger.

What I'm going to do now is create this nested data frame with a combination of some dplyr function and a tidyr function. I'm going to take the gapminder data, then I'm going to group it by continent and country, and then I'm going to nest it. Let's see what this looks like.

Now instead of a 1,700-row data frame—before we've got one row per observation, so one row for each country for each year—now we have one row for each country. If we want to get the specific data for that country, we're going to have to dive into this list. If you've used R for a while, you might find that `str` is your go-to method for understanding the structure of an object. Unfortunately, `str` is not super useful here as it gives us a lot of output.

I'm going to drill into that data variable and look at the first value. If we look by country, the first row is Afghanistan. This is all the data for Afghanistan. For each year, what's the life expectancy? Then we have a few other variables that we're not going to talk about, like the population and GDP per capita.

Does that make sense? What we've done is we've gone from this one big data frame to one data frame per country. Instead of having that lying around as a list, we've stored it as a column of our data frame, which makes it easy to identify because the other columns are the name of the country and the name of the continent.

How many of you have seen this guy before, the pipe? If you haven't seen it before, this operation is the same as this. The pipe, which is often pronounced “then”—so, `x` then `f(y)`—takes the thing on the left-hand side and feeds it in as the first argument on the right-hand side.

The pipe is syntactic sugar. It doesn't change what code does or what it means, but it makes it easier for us humans to read. When you read pipe code, you can read it as this imperative sequence of operations: take the gapminder data, then group it by these variables, then nest it. Behind the scenes, that's exactly the same as this code.

Functions are great because computer scientists have studied functions for a very long time. We understand how functions work and how to program with them. But the problem is, to read these nested functions, you've got to read from inside out. That's a little challenging to do. All the pipe does is rearrange the code in a way that is more optimal for humans.

I think this is really important because code is a medium of communication. It's not just a medium of communication between you and the computer, but it's a medium of communication between you and other people. Every project that you work on, you're always working on it with at least one other person, and that's future you. You really don't want to be in a situation where future you is cursing present you because you did a terrible job of writing your code and now you've got no idea what was going on. I've experienced this many times.

I'll look at my code and it's not only like a stranger has written it, but a potentially insane stranger has written this code and I have no idea what it does. It's really valuable when you're writing code, even if you think it's going to be throwaway code that you're never going to look at again—that's always the code you end up relying on later on. Very important to invest time in making sure your code is easy to understand, and the pipe is a great way of doing that.

We've got a data frame. We've got one column that gives us the name of the country. We've got another column that has a whole lot of data frames. Each one gives us the data for the individual countries. What we want to do is fit a linear model to each of those countries.

A very simple linear model. I'm going to predict life expectancy based on the number of years since 1950. This is not necessarily a model that I believe in. I don't think this model is true, but I think this model is useful because when I fit this model and I look at what remains, I've removed any linear trend. Models don't have to be true in order to be useful.

I've got 142 countries, 142 data frames, and I'm going to end up with 142 models. Why not put those models in a column of the data frame as well?

This all works because the definition of a data frame is it is a list of vectors that all have the same length. A list is a vector, so you can have a column that is a list. A list can contain anything in R. You can easily have a list of data frames or a list of linear models. This is all perfectly legitimate R code, and tidyr and dplyr provide a little bit of infrastructure to make your life a bit easier.

I think the important thing here is that using these list columns is useful because it keeps related things together. If this is your data, this is the name of the country, and this is your model, and this is the continent, if you decide you want to focus on one continent, say Africa, you have to subset this vector, you have to subset this vector, you have to subset this vector, you have to subset this vector. If you forget to subset this vector, then at some point you're going to try and combine them together and they're not going to line up. And if you're unlucky, you won't get an error message; it'll silently do the wrong thing.

This is very much like if you've ever had the experience of working in Excel: you go to sort a table by a column, and instead all Excel does is sort that individual column, effectively randomizing your data. You want to keep related things together and you want to keep them in a data frame because then you act on them as a whole. You never have to think, “Oh, well, I changed the order of this vector, so I've got to remember to reorder all the others.” The data frame provides the infrastructure to do that for you automatically.

To fit the models, first of all, I'm going to define a little function here. It is going to take a data frame as input and it's going to return a linear model as output. Then what I'm going to do is I'm going to say take the data, split up by country. I'm going to use `mutate`. That is going to add a new variable.

That new variable is going to be called `mod`, short for model. This is what it's going to be. I'm going to explain the `map` function in a bit more detail shortly, but the basic idea is `map` is going to take each element of this list, each data frame, and it's going to apply this function to it and it's going to return a list. This is going to transform or map a list of data frames into a list of linear models using this function as the translator.

## Functional programming

You might wonder, why use this fancy `map` function that no one's ever heard of? Why not use a good old-fashioned `for` loop? If you've used R for any amount of time, you've probably heard someone tell you that `for` loops are bad and you're a bad person for using `for` loops. This is absolutely not true.

But there are some advantages to taking the next step beyond `for` loops and learning these techniques of functional programming, which is instead of you writing the `for` loop every single time, you're going to use a function that does the `for` loop for you. In some sense, this is all about being lazy. Instead of you doing the work, rely on the work that someone else has done. I'm going to try and illustrate these ideas using some cupcake recipes as motivation.

Here is a cupcake recipe. This is a real cupcake recipe from the Hummingbird Bakery Cookbook. How many of you know about the Hummingbird Bakery? It's a fairly famous bakery here. How many of you have made a cupcake in your lives?

Cool. If you've ever made a cupcake before and you read this recipe, you'll notice it's quite explicit. Put the flour, sugar, baking powder, salt, and butter in a freestanding electric mixer with a paddle attachment and beat on slow speed until you get a sandy consistency and everything is combined. Or my favorite instruction here is continue mixing for a couple more minutes until the batter is smooth, but do not overmix.

Worst advice ever. Don't overmix. You can take that as given. Don't undermix it either. Don't overbake your cookies.

This is great the first time you've made cupcakes. It's very explicit. It spells everything out in detail. But now imagine you've mastered vanilla cupcakes and you want to go on to make chocolate cupcakes. What is the difference between a vanilla cupcake and a chocolate cupcake?

If I switch back and forth, you might notice that you put cocoa in a chocolate cupcake. You can imagine this is like a 100-page cookbook that tells you how to make cupcakes and every page repeats this information and changes a few small things. This is important because now that you've mastered vanilla cupcakes and chocolate cupcakes, maybe you want to go on to invent your own cupcake recipe. It's useful to be able to easily see what are the parameters that are the same and what are the parameters that are different, but it's hard to follow because there's so much text here.

What I'm going to do is I'm going to refactor this recipe. I'm going to rewrite it as if I was rewriting a function to be easier to understand. One unfortunate story about this cookbook: my friend in New Zealand recommended it. She said this is a really great cookbook.

Then I bought it and made some cupcakes from it and they turned out terribly. I complained to her and I said this is a terrible cookbook. But it turns out, unfortunately, I bought the American version, which uses these ridiculous, like, a scant three-quarters of a cup of sugar instead of reasonable weights and metric measures. The first thing I'm going to do in this recipe is I'm going to convert it to reasonable units.

The next thing I'm going to do is I'm going to rely on some domain knowledge. I'm going to assume that you've made some cupcakes before or you've done some baking before, and I can reduce the recipe to this: mix these things together until sandy and then beat them in with the wet ingredients.

This is an amusing historical anecdote: when I was a kid growing up, I did quite a lot of baking with my mom, and her recipes always really annoyed me because they're just a list of ingredients and then it would say “bake, hot oven, 10 minutes.” There were never any instructions. It was just assumed that you would know based on the ingredients what to do with it. At that time that really frustrated me. I rewrote all of these recipes with very explicit instructions about what to do, and now I'm rewriting recipes in the opposite direction.

There's one other thing we can do here that's going to make it easier to generalize. I'm going to use some variables. I'll say beat the dry ingredients together and then mix the wet ingredients. Now that I've done that, I can put multiple recipes on a single page.

This is useful because we can now see precisely what is the difference between a vanilla cupcake and a chocolate cupcake. It's not that you add cocoa. It's that you substitute flour for cocoa. This is useful because now if you made this cupcake and it wasn't chocolaty enough, it's obvious what to do. You put more cocoa in instead of flour. Or if it was too chocolaty, you'd put more flour and less cocoa.

Now that we've done that, the next step is to start thinking about these recipes as data. I can now put them in a data frame and I can fit even more recipes on a page. I've now added a recipe for lemon cupcakes. What's the difference between a lemon cupcake and a vanilla cupcake?

Instead of adding vanilla, you add some lemon zest. This is important because if you want to go on and generalize to create new types of cupcake recipes, now you can see what's the same, what's normally the same, and what's different.

Here's another recipe: red velvet cupcakes. You can see immediately that these are a little different. They have more flour, they have no baking powder, they have more sugar, and they have more butter. Right away you know this is going to make a bigger mixture, but it's not going to rise as much, probably.

There's still one egg, right? Because eggs come in integer quantities. Although, interestingly, if you get into baking, the integer number of eggs is not accurate enough, and it's even better to weigh out like 40 grams of egg, which I assure you is quite frustrating.

What's this got to do with programming? Here are a couple of `for` loops, and I want you to look at them for a couple of seconds and see if you can figure out what they do. What's the same between these `for` loops, and what's different?

There are three parts to every `for` loop. Your `for` loop should always start by allocating space for the output. Here I'm going to make a vector of doubles that's the same as one element of this vector for each column in the `mtcars` dataset. It's the first part. You always want to do this or your `for` loops are going to be terribly slow if you have to grow the output at every iteration.

Then we're going to iterate. We're going to say for one over `seq_along`—how many of you have heard of `seq_along` before? `seq_along`, let's quickly demonstrate that. Say we've got 1, 2, 3. It gives me a sequence of integers the same length.

It's like this. What happens if I have two elements in this vector? I get the numbers 1 to 2. What happens if I have one element in this vector? What should happen if I have a vector with no elements in it? I should get no integers.

That's what I get with `seq_along`. I get an integer of length zero. But if I use `1:length(x)`, R is going to helpfully count back from 1 to 0.

Normally you don't deliberately use zero-length vectors in your code, but you want to protect against accidentally using it because that's not going to give you an informative error message. You're going to get this weird error message somewhere later down the line that you're going to have no idea what's caused it. `seq_along` is a little protection.

We've got the output. We've got what we're looping along, and then we've got the operation: extract the i-th column of `mtcars`, compute the mean, and then save it in the i-th element of this vector. What's the difference between this `for` loop and that `for` loop? We're computing the mean in this one and the median in that one.

The problem with `for` loops is that they tend to emphasize the objects that you're working with, whereas what's important is the action. This is the critical difference between these two `for` loops, but it's hard to see it because it's like 5% of the total characters I typed is what's different. It's hard to see what's different if there are a lot of things that stay the same.

What I think you should do instead, or what you should learn to do over time, is use a function that wraps up that `for` loop. I'm going to show you the functions from the purrr package. These have many analogues in base R, but the functions in purrr are more consistent and have a few shortcuts that tend to help you out.

This code does exactly the same thing. We're going to take each element of `mtcars`, we're going to apply the mean to it, and we expect that the output is going to go into a double vector. Indeed, if we look at the code for that `map_dbl()` function, this is exactly what we see. We see exactly that same code we used before, but instead of using a specific function like `mean()` or `median()`, that's now an argument to the function.

In R, functions can take other functions as arguments, and this allows us to write not a specific `for` loop, but a generic `for` loop. This is somewhat of a convenient lie. The source code to `map_dbl()` doesn't look like this because, for various not really important reasons, I've decided to write it in C rather than in R.

But this is what it's doing behind the scenes. It's still doing the same thing. It creates the space for the output, iterates over each thing in the input, calls the function on it, saves in the output, and then returns it.

There are lots of other functions. If we've got a function that returns doubles, you might imagine we also have a function that returns integers. We have a function for characters and for logicals. Then the most generic form of all is `map()`, which returns a list. This is the most general because anything in R can go inside a list.

Those functions have all varied in their outputs. These functions can also vary in their inputs. For example, `map2()`, instead of taking a single vector `x`, takes a vector of `x` and `y`, and it loops through those in parallel. It calls `f` with the i-th item in `x` and the i-th value in `y`.

You can imagine `map3()` and `map4()` and so on, which don't exist because there's a more general form called `pmap()`, short for parallel map. If you're going back to the cupcakes analogy, when you start thinking about recipes as data, in R you can even think about functions as data. Here I've put the list of functions I want to apply in a list, and I can use some pretty terse purrr code to, for each of these functions, compute it for each element in this data frame.

I'm moving up higher and higher along this tower of abstraction, and maybe you'll never get to this point, but still this idea that you can write a function that wraps up a common pattern of `for` loop is a really powerful idea.

## Back to Gapminder

Let's get back to the Gapminder data. This is where we started. We've got one line per country. This is where we want to end up, where we have one model per country and we've summarized that model in a couple of different ways.

The first thing we did was to nest the data using tidyr, so we go from this form where we have an observation per row to a group or a country per row, and the individual data is now stored in a list of data frames. The next thing we're going to do is fit the linear model to each country. Now you can understand what this `map()` function does. It's going to take each element of this list of data frames and it's going to send it into this function. It's going to save the results into a list.

Let's do that to confirm I'm not lying and this really does all work. If we print this out, you can see we've got a data frame with four columns: the continent, the country, this list of data frames, and now this list of linear models.

Again, if you look at `str()`, it's going to get progressively less and less helpful, unfortunately. You'll notice it takes some time to print all that. One of the other things we have yet to work with the RStudio IDE team on is to make it so you can more easily explore these objects without being overwhelmed with output.

But I want to point out one of the reasons we're doing this, coming back to this idea of a data frame that has list columns: now I can say I want all of the things to do with Africa, all of the countries in Africa, and this carries everything along for the ride. I get the data and I get the model, and I don't need to think about having to subset all these pieces separately.

## Models → tidy data

But now that we've got this list of linear models, what can you do with a list of linear models? Not a lot. What we're going to do instead is take these linear models and we're going to turn them into tidy data frames. The thing that's great about tidy data frames is you already have lots and lots of tools for dealing with them. You can visualize them with ggplot2, you could manipulate them with dplyr, you could even think about modeling them if you wanted to go really crazy.

To do this, we're going to use the broom package by David Robinson. It works for a very wide variety of model objects in R. It's going to convert them to different forms of tidy data.

What sort of data can we get from a model? Here I've pulled out the data for New Zealand. I've fit a linear model to it. What can I get out of that linear model? There are three things.

I can pull out model summaries like the R-squared. Model summaries tend to fall into two camps. They're either a measure of model quality like the R-squared, or they're a measure of model complexity like the degrees of freedom, or they are some attempt to compromise between complexity and quality like the adjusted R-squared or the AIC or the BIC. For these, you've got one row of these per model.

Then we also have data about the parameters in the model, the estimates of the parameters. You can also imagine, I'm not showing them here, but each of those estimates has an associated standard error and a t-statistic and a p-value and so on. Then we have values where we've got one row for each row in the original dataset. These are things like the predicted values, the residuals, and so on.

The broom package gives us tools to extract each of these. `glance` is going to give us the model summaries. We have one row per model. `tidy` gives us the model estimates, so we have one row per estimate per model. Finally, `augment` gives us the things at observation level, so we get one row per observation per model.

Let's do that. Let's compute all those. Again, we're going to use `model` and we're going to use `map`. I'm going to take each of these models and I'm going to tidy it. I'm going to take each of these models and I'm going to glance at it. I'm going to take each of these models and I'm going to augment it.

We're going to end up with a data frame that looks like this. Now I've got a list of data frames, that's my original data, a list of linear models, a list of the model statistics, the parameter statistics, and the observation statistics. You might wonder, what can you do with a list of data frames?

Hopefully we can do the opposite thing that we did before. Remember earlier we took this regular data frame and we nested it to get this nested data frame. Now we want to do the opposite. We want to go from this nested form back into the unnested, the regular form.

Let's have a look at that. I'm going to calculate those statistics. I'm going to do one other thing, which is I'm going to extract the R-squared from the `glance` and add that as a specific column. You can see here, we can see the R-squared of each model.

This is a regular column of doubles. Nothing special here. There's one R-squared per model. We could do things like sort all the models based on their R-squared. We can see Brazil has a 0.998 R-squared, which is pretty high indeed.

Looking at those R-squareds in a table is not that useful. We can instead plot them, which, that plot's not very useful either. I'm going to zoom in. Here I've got R-squared on the x-axis, the countries on the y-axis. You cannot read those labels, but that doesn't matter because you can see the main story here.

That most of these countries, the model fits really well. We've got a bunch down here where the model is terribly bad, another bunch that are progressively getting better but still pretty awful, and then maybe another break around 0.75. I made a little Shiny app to explore those so you can see. These are plots of the countries that had an R-squared of that model between 0 and 0.25.

Why did these countries not fit our linear model very well? The statistical reason is that these are not straight lines. Something else is going on in these countries and, unfortunately, at this level, these R-squareds, these are all bad things that have happened to countries. We have civil wars. But for most of these countries, the main thing that's had this massive effect is the HIV/AIDS epidemic.

We could look at that other group between 0.25 and 0.5. You see a lot more African countries. If we go between 0.5 and 0.75, no idea what's going on with Bulgaria, but a different pattern to every other country. Again, we see civil war in Cambodia, HIV and AIDS, the Iraq War, North Korea, and I think I don't know anything about Liberia, but I don't think there's many data points here, but something bad happened there as well.

How did we make those plots? The key idea is to unnest the data to get it back to a regular data frame. If you unnest that data column, which if you remember has our original data frames, that is going to give us back our original data except that we have this additional R-squared column.

Remember we've got one R-squared per model. What is going to happen when you unnest the data to have one row per observation per country? There's still only one R-squared per model. Each model is for a country, so that R-squared is going to be constant within a country. Duplicated out to fill in that data frame.

Or if we look at the `glance` data, remember `glance` gives us the model summary. This for each country gives us the R-squared, the adjusted R-squared, the sigma, the p-values, degrees of freedom, AIC, BIC, etc.

Or if we unnest the `tidy` data, we get the coefficients from the model. Each model has two coefficients, so that means each country is going to get two rows here. We see the term, the intercept, and the slope, their estimates, and the other variables that didn't get printed out include the standard error, t-statistic, and p-value.

I want to do a plot with intercept on the x-axis and slope on the y-axis. This data is not quite the right form for that, but it's a data frame, so I can use, for example, the tools in the tidyr package to get it around the right way, and then I can plot it.

In this plot, again, we've got one model, one point for each country representing the model that we fit to that country. We've got the expected life expectancy in 1950—that's the intercept—and the average yearly improvement. One thing I've done here is I have sized the points according to their R-squared. That's because you want to be careful about interpreting the coefficients of models that fit very poorly. The fact that this had a very poor R-squared suggests that a straight line is not a good model for this dataset, so there's no point trying to interpret the coefficients because they don't do a good job of explaining what's going on.

But there are a few interesting things here. There's no data up here in this triangle. What would a point in that triangle represent? If you imagine a point up here, that would be a country that had very good life expectancy in 1950 and has improved rapidly since.

This is quite positive. This is saying the countries that were worst off by and large in 1950 have improved the most. The worst-off countries are catching up to the best-off countries. Although we have this, Africa, which is the HIV/AIDS epidemic, which is not.

We could also unnest the augmented data. Remember, that gives us one row per observation per model. We can see the fitted values and the standard errors and the residuals and various other residual diagnostics. We can use this to plot an overall summary plot.

I'll do this one first. This is on the y-axis the residuals from the model; the x-axis is the year. Each line is a country, and then I've fit an overall smooth curve through all these residuals. If you saw this sort of residual plot when you're fitting a model normally, you'd think, well, something looks not so good here. I've got some clear nonlinearity. I probably need to go back and improve my model.

I'm not going to do that here because I don't do real data analyses. I can stop whenever it gets too complicated. But hopefully you can see how the same ideas would apply. You could refit a new model and then proceed through these same steps.

In this case, I could also facet that residual plot by continent, and you can see that most of that unusual pattern seems to be coming from Africa, but maybe we're also seeing a little bit in Asia as well. Even though that linear model did do a good job of getting an R-squared of 0.99, maybe there's still something that we're missing and we could go back and create a better model.

There are three main ideas that I showed you today. The first idea is that you can put anything in a list and you can put a list in a data frame. That means you can store anything in a data frame. This idea of a list column is powerful because it allows you to store related things together. It allows you to keep the data frame connected to the model that was used to fit it.

You can imagine there are lots of situations where this occurs. In this case, I was splitting up by country, but you get similar combinations of data and models when you're doing bootstrapping or cross-validation. This is a useful technique for keeping related things together.

My second piece of advice is I think it's really useful to learn a little bit about functional programming. You don't have to. For loops are great, and if they solve the problem, that's fine. But I think there are some big advantages to learning these techniques.

It's not that you can now do something you couldn't do before, but you should find that you can do things with much greater ease. It's easier to write a for loop, it's easier to iterate over these things because you don't have to write all that code for the for loop. You can call one of these functions and you know that those functions are well-tested and used by lots of people, so it's unlikely that there's going to be an error. The chances of you accidentally making a mistake in your own for loop are much higher.

Finally, if you want to understand what's going on with your models, a powerful technique is to turn them into tidy datasets because you've lots of tools for working with tidy datasets. The best way to do that, in my opinion, is to use the broom package by David Robinson.

## One more thing

I wanted to finish with one other little thing that I've been working on recently. This is a collaborative project between me and Wes McKinney, who's the author of the pandas project for Python. This is a new project called Feather. The goal of Feather is to solve this problem.

Here I've taken this CSV file, a large CSV file that's lying around on my hard drive, about 600 megabytes. If I read it in using, say, `read_csv`, that's going to take about 14 seconds. The goal of Feather is to provide a binary file format that can be read and written much more efficiently than CSV files. If I write that out to disk, it's going to take about 3 seconds. Currently, Feather files are often bigger than CSV files, but they can be read in much more efficiently.

The other advantage of Feather files is that you can share them with people using Python and, in the near future, Julia and Go and lots of other languages, and they also retain all of the type information. When you save out a CSV file, you lose the information like this is a date or this is a factor rather than a string. Feather preserves all that information so you can read it back in without losing that important metadata.

You may have used RDS for this in the past with read/write RDS or `saveRDS` and `readRDS`. They are a similar idea. The two problems: they're quite a lot slower than Feather files and, of course, they're limited to R. You can't load them in from another programming language.

I wanted to finish off to give you the names of the most important things I talked about today. I think in the age of Google, the most important thing you need to know about something is its name. As soon as you know the name of something, you can Google it and find out the information you need to know. If you don't know the name of things, it's much more challenging.

I used dplyr today for working with data frames and purrr primarily for working with lists. Then I used tidyr to convert between the regular data frame and the nested data frame, which contained a list of smaller data frames. If you have models and you want to turn them into tidy data frames, broom is your tool of choice.

If you have used plyr before, you might notice some similarities between what you have done with `ldply` and `dlply`, or if you've used dplyr and you've done some stuff with `do` and `rowwise`, what I've talked about today is an alternative workflow for solving those same problems, and I think it is by and large a much better workflow.

If you'd like to learn more about any of these techniques, I'm currently writing a book with Garrett Grolemund called *R for Data Science*. The goal of that book is to take you from knowing nothing about R or programming to being a reasonably well-to-do data scientist. It is in progress, but everything is available online, and if you have any feedback, I'd love to hear about it. Finally, if you'd like to learn more about Feather, you can go to Wes McKinney's repo where he and I have been working. Thank you.

Thank you so much, Hadley. Fascinating stuff. I can already see how nested data frames in there change my workflow. I'm going to be back in a minute and I'll explain who I am for those wondering, but first of all, I want to introduce Rob from MDN, who's one of our sponsors today, and Rob's going to host our Q&A.

We've got a couple of microphones. We'll get round to you; have your hands up and your questions ready. It's all being filmed as well, as I just said, in case you're frantically scribbling notes. We will make the slides available and the video and the audio available as soon as we can. Thanks, Rob.

I've got a very quick minute to do a shameless plug here. Ourselves at the Women in the Data Lab, we host a meetup group. It's the last Thursday of every month. It's in the Data Lab's building.

It's Data Science and Technology Scotland, and the purpose of the group is primarily to bring together students, academics, commercial practitioners, anybody with an interest in data science, analytics, and tech energy within Scotland. Regularly hosting some pretty interesting people who are talking about primarily applications of data science within commerce. The last chap we had along was looking at how data science impacted upon customer experience within organizations like telecommunications companies. Then the past other guys there, one of the more interesting chaps we had was an algorithm developer, data scientist from Netflix explaining how the process worked.

Anybody who would like to come along, last Thursday of every month, hosted at the Data Lab's offices, you are more than welcome. As Rob mentioned, I work for a company called MDN Solutions. We are a Glasgow-based people solutions and recruitment business. We specialize in data science.

Myself, two of these handsome gentlemen over here, and another two there, we are all going to be in and around for the next half hour or so. If you're looking for anything in the way of market knowledge, advice, guidance perhaps of where careers might go beyond academia, or whether or not you're just interested in a bit of a chat, please come forward, say hello to the guys in the room, and we're more than happy to give you any better advice if that's what you're looking for. These chaps are going to work one side of the room each, and then bring the microphones over so that it can be heard. Thanks.

Got a question.

## Q&A

**Audience:** Thank you. In a data frame, usually each column has an enforced class. When you're using it like this, each one is on this, and the lists can contain anything, so it's not consistent and enforced. Are you ignoring that or do you have something to enforce it, like a stricter structure?

**Hadley:** Let's make this concrete. When you have these list columns, you'll notice here that each of these things is a linear model. There's nothing stopping you from putting something else in there. You could put a table in there in this one, you could put a data frame in this one, you could put a function in this one. There's absolutely nothing to stop you from doing that except your own common sense.

I'm going to be relying on the fact that by and large you're going to work with these things using a map function. I think it's going to be fairly difficult to accidentally end up with different things in here. That's my belief currently. I don't believe I need to worry about it, so for now I'm not going to worry about it. If it turns out that people really do like to do bad things, then I'll think about it.

But this is in line with the philosophy of R: R lets you take that loaded gun and point it at your foot and pull the trigger if you want, and it's up to you to avoid doing that to yourself.

**Moderator:** Any more questions? Does someone else want to ask a question? We'll get the microphone to you in preparation. Up the back on the left, yeah.

**Audience:** Hi, thanks for the great talk.

A comment briefly strikes me that the workflow you're describing here is a really different approach to what a lot of my peer friends and colleagues in the social sciences do, where they have a data set and the first thing they want to do is fit the one big model to rule them all. It's really challenging to break them of that notion that that's the way it should be done.

I guess two questions. First, with broom, what kinds of models does it work with well? Is it extensible at all for any other kinds of models you might fit?

In terms of my own experience doing some of this functional stuff, creating data frame columns that are lists, I've occasionally had issues where there's some subset of the data that breaks the function I want to run, and it crashes the whole thing rather than storing some kind of null or error. That might be something that would be worth thinking about for the future.

**Hadley:** I'm going to answer both of your questions with Google searches. The first one, if you go to the broom homepage—you can't unfortunately Google for broom, you have to Google for broom and R. But you see this is the list of packages that it currently supports, which is quite comprehensive. David, the maintainer, is fairly active at adding new packages. If you do want to do it yourself, it's a fairly simple process to do so.

The other challenge when you're doing these map functions: the whole thing either succeeds or the whole thing fails, which can be frustrating. purrr provides another function called `safely`. `safely` works a little bit like `try` in base R, but `safely` is a little bit different.

First of all, it's an adverb. `safely` takes a function as an input and returns a modified function. What it does is it makes a function that always succeeds. It changes the output so that the function always returns a list of two things: the first is a list and the other is an error. Every time you run it, either the error is empty or the result is empty.

You can relatively easily work with this, and you can see there's some examples on this page. This is again the R for Data Science examples further on. Typically you want to do two things when you have an error. You want to extract the results that succeeded and work with those, and then you want to find the inputs that failed—and it's the other way. These are the inputs that failed, these are the results that succeeded, and then work with those. purrr also provides you with functions to make that as easy as possible.

**Moderator:** Another question, did you get the mic here?

**Audience:** The data frames you're talking about, are those bog-standard basic data frames or are those the data tables that people have talked about recently?

**Hadley:** The answer to that is slightly neither. These are what I call tibbles. Tibbles are like 90% regular data frames, but data frames were invented 20 years ago. Since they were invented, we've, I think, determined that some parts of what data frames do are good and some parts of what they do are annoying and stupid. What tibble does is it takes the good parts and, in my opinion, makes the bad parts go away.

For example, there's a function called `data_frame` which is a replacement for `data.frame`, and the main difference is it does less. It tries to be less helpful. For example, it does not convert your character vectors into factors for you.

Tibbles have some other behaviors around subsetting that make them more consistent. If you try and access a variable that does not exist, you get an error rather than a null. Or if you subset a regular data frame with a single column, you'll get a vector back. No matter how you subset a tibble, you'll always get another tibble back. They're a thin wrapper around data frames that make life generally easier and errors more obvious.

**Moderator:** Next question.

**Audience:** Hey, I was wondering, is there any ability to do parallelization within the map functions?

**Hadley:** There is not currently within the map functions, but there is a package called multidplyr—this is still mostly a proof of concept—which allows you to take a data frame and spread it across multiple cores in your computer. Then all of the dplyr functions work in exactly the same way that you're used to, but transparently the request is spread across multiple cores. You could use multidplyr and, because the workflow I showed you used `mutate`, you get parallelization for free.

At some point I think purrr will support some parallelization built in as well. I'm waiting for the distributed R project to get a little further and provide a common API across not just multiple cores but cluster APIs and Spark and all that kind of stuff as well. Definitely, it's in the works. You can play around with it with multidplyr now, but there'll be more in the future.

**Moderator:** Another question.

**Audience:** I used R when it was called S, so that was a while ago. I've recently started using it again, and I'm finding with the code on the web, most of the code seems to work because I'm using a newer R version. I wondered what your advice was for how to upgrade your things—used to work before for me, but I need to move to the next section, I think, and then—

**Hadley:** I think you're looking for this page. It's called HipsteR: Re-educating People Who Learned R Before It Was Cool. This is written by Karl Broman, who also learned R a long time ago, and this is his notes on what you should learn to update yourself.

I don't know, I don't think if you Google for hipster you'll find this, but if you remember, I Google Broman hipster and it seems to reliably get me to this page. Obviously I like this page because it tells people to use my stuff, but—

**Audience:** Can I ask a quick question as well? That tibble thing that you talked about, where else would one find it?

**Hadley:** Tibbles were originally inside of dplyr, and this tibble package is now a separate thing. If you use dplyr, you get it for free. If you want to use this outside, without dplyr, you can use the tibble package, which is available on CRAN.

**Moderator:** Another question then.

**Audience:** I call it next door and then R, but it's S too, but I've learned it's done a bit more in between as well. Looking at your data that you presented, my first approach to that would be to fit a linear mixed model with country as a random effect.

**Hadley:** Right.

**Audience:** Would you ever think of doing that?

**Hadley:** Absolutely. I would argue that doing that as the first thing would be a mistake because I think one thing that is challenging with this data set is, a lot of the countries, a linear model fits very well. The other countries you need some kind of quadratic term. I think working your way up to a single model is a really good idea, but my approach is always, start with the simplest possible thing and then work your way up because it's easier to diagnose problems along the way to a complicated model because, if you've—

**Audience:** Yeah.

**Hadley:** Yeah, I agree. I think you are better off starting like—sure, that might not work, and it might be absolutely necessary to have a single model to pool enough information to get reliable estimates. I worry that people fit very complicated mixed effects models that they don't understand.

I think the other problem is you pick the model you want to fit that's really complicated, includes all the scientific things and all the interactions you believe in, and then it doesn't converge. You're like, well, I'll drop this variable off. And it still doesn't converge. You're like, well, I'll drop that variable off. And now it converges and you're happy, right?

I'm not saying you can't make mistakes with this, but I think thinking about going in both directions is really valuable.

**Moderator:** Thanks. Any more questions, folks? Got one behind you.

**Audience:** Hello.

Hi.

I am worried that R is becoming a little bit untidy. On the facilities offered by base R for data manipulation, and then on facilities offered by dplyr, for example, I know you're offering us better pipelines with broom and so on. Who knows, in a few months' time this thing will move on again.

To step back from R as a whole and not just your packages, the ambition is untidiness. Is there any prospect of any of your packages becoming merged into base R and replacing the things that it does better?

**Hadley:** No, there's no possibility. I had a really interesting conversation once with John Chambers, who designed the S language which R is based on. I said the same thing to him, like, I want to have one right way of solving it, like I want a best practice. If you're going to do this, there should be one right way of doing it.

To John, that idea was really unappealing. He wants you to be able to solve problems using multiple different approaches. Regardless of where you fall on the spectrum of having many different ways to tackle the same problem or always having one right way, the reality is that R is very much on the “there will always be many different ways to solve a problem” end. I think you have to accept it. If you rail against that, you'll become unhappy.

You have to accept that R is like a language of freedom, like lots of people can approach problems in lots of different ways. I think there's a small danger of R regressing into mutually incomprehensible dialects, but I think there's enough shared code, and increasingly people are doing more and more in public. I think there's going to be dialects, but it's going to be like Scottish and English. You're still going to have to understand each other most of the time, but it's not going to go too far apart.

Personally I would like to have a very tidy language, but that's just not going to happen.

**Audience:** Couple of good questions. It looks like every generation of programmers is being told to rediscover functional programming, which has been around for ages. Why do you think is it so hard, and will your packages make it easier?

**Hadley:** I think, for many, many domains, functional programming is not a terribly good fit. I think often I see people arguing online, like, is object-oriented programming better or is functional programming better? The functional programming people say, “Yes, it's obviously better because every problem I've worked on it's been better.” The object-oriented people say, “Well, for every problem I've worked on it's been better.” That's completely true because you've been working on different problems.

I think for data analysis in particular, functional programming is a good fit because you're often doing the same thing to many different examples. I think the other thing is that functional programming is not the most accessible discipline in computer science. This cupcake analogy has taken me a long time to get to because it's so deeply internalized into me as to why functional programming is useful. It's hard to explain to other people.

When the benefit is so clear to you, it's hard to not come across as evangelical, like, “You learn functional programming and be saved,” which is not generally a terribly successful conversion technique. I don't know, I'm hopeful. I think functional programming is a big part of R. The goal of purrr is to take the parts that don't work so well and provide wrappers around them and give a consistent interface, and we'll see how it goes.

**Audience:** My second question is, I see a similarity between your frame of data frames, which is a great idea, with multidimensional modeling in general, cubes, etc., which in some ways solve some of the performance scalability issues. Do you feel that this is an analogy that makes sense, and is there some symbiosis there, or is it?

**Hadley:** Yeah, absolutely. I think there's lots of different ways of thinking about these types of structures. One thing that I have found helpful is talking to people in different domains and different disciplines who think about these very differently. If you talk to physicists, these are like tensors or they're multidimensional arrays.

Some of the art of making this useful is putting it into a framework that is already familiar if you've used R. That by and large means data frames. Certainly R does have matrices, it does have arrays or tensors, but by and large they are not terribly well supported in the language. There's no reason that they couldn't be. Someone could sit down and build out all of those tools to make them possible, but it hasn't happened, whereas there are lots and lots of tools for data frames and they're very useful.

One thing along that line is Jan de Leeuw, who is a now-retired UCLA stats professor. I don't know if you've heard of APL before, but it's the original programming language for manipulating high-dimensional arrays. People make fun of Perl for being unreadable, but APL originally had a special keyboard that you needed to use with it. APL is incredibly terse, but the ideas are really well thought out. Jan has been pulling some of these ideas and writing R functions around them.

I don't know, thinking in arrays doesn't come naturally to me because I use data frames all the time. But I think there's absolutely an equivalent set of tools you could build around arrays, but they're a little too foreign, I think, to most people who use R. If you do work with arrays in R, you're almost always better off converting them to data frames and things become much simpler.

**Audience:** I'm on the team of sort of untidy R, and I got by with data.table and then started using dplyr, and now I have some kind of a mishmash of the two, and I'm getting a little bit of a headache trying to figure out what. Should I just ignore data.table, in your opinion, or should it?

**Hadley:** I think you should ignore data.table until you have more than 10 GB of data. data.table is incredibly fast. I personally believe that it's sacrificed some stuff on the altar of that speed. That's my personal opinion, and some people don't agree.

One big difference between data.table and dplyr is that data.table does everything using subsetting. In data.table there's one function that does everything that 15 functions do in dplyr. I think you can tell, are you going to prefer data.table or dplyr, by thinking about that.

Some people think, “One function that does everything—why would you want to use these 15 verbose, wordy functions? That's so much typing. data.table is way better.” Other people think, “You've got one function that does everything. How do you possibly remember how it works?” If you're that type of person, dplyr is going to be more natural.

I think there's some kind of breakdown, whether it's psychological or experiential, but some people really are very passionate lovers of data.table and other people are very passionate lovers of dplyr. But personally, the type of problems I work on do not need the speed of data.table, and I find dplyr—obviously it's easier for me to understand because I wrote it, but I do genuinely believe for most people it's easier to understand because it is more verbose.

You can read it as a sequence of operations. You've got all of these hints there that, when you come back to code that you wrote three months ago, you've got much more to remind you of what's going on. With data.table, very concise. You can probably write code faster. If you're using it every day, you can read it very efficiently, but I personally believe that it's going to be harder to understand in the long run and harder to communicate with other people.

**Moderator:** Any more questions? Anything else? Excellent. I think we'll wrap up Hadley's talk there. Thank you very much, Hadley.
