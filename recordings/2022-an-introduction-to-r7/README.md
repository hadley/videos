# An introduction to R7

Today I want to give you a bit of a first look at this new OOP system for R called R7. Obviously, I'm giving this talk, but I didn't do all the work for this talk. This is a joint effort from the R Consortium working group on object-oriented programming. I'll talk about that later because I think that's a really important part of this project.

## Why do we need OOP?

This is not just some idea that I've had. It's a team effort from a number of very important stakeholders in the R community. But to begin, I wanted to talk about why do we need OOP? I want to do that by talking about this bizarro function.

The goal of this bizarro function is to take an R object and turn it upside down somehow. For example, if we've got a numeric vector, maybe we'll flip the sign. Or if we've got a logical vector, maybe I'll turn trues to falses and falses to trues. Or if I've got a character vector, I'll flip the letters in each of the strings in that vector. Or if I've got a factor, I'll flip the levels. If there's anything else, I'll throw an error.

![The slide shows an R function named bizarro with an empty body, before its type-specific behavior is added.](images/00065.jpg)

Introducing the bizarro function.

![The function checks is.numeric(x) and returns -x. The example bizarro(1) returns -1.](images/00073.jpg)

Handling numeric inputs.

![An else-if branch checks is.logical(x) and returns !x. The example bizarro(TRUE) returns FALSE.](images/00079.jpg)

Handling logical inputs.

![A character branch applies str_reverse(x). The example bizarro("abc") returns "cba".](images/00085.jpg)

Handling character inputs.

![An if-else chain negates numeric values, inverts logical values, reverses character strings, and reverses factor levels.](images/00091.jpg)

The bizarro function handles four R data types.

What's wrong with this function? There's nothing really wrong with this function because it's so simple, you can already see it on one slide. But there are some problems with this kind of general approach.

![A final else branch calls stop("Not supported"). The example bizarro(bizarro) produces that error.](images/00097.jpg)

The function rejects unsupported inputs.

![A new slide poses the question without listing any problems yet.](images/00103.jpg)

What is wrong with this function?

The first one is, as we handle more and more types of data, this function is going to get bigger and bigger and bigger, and you're going to have to have all of that code in a single file. If you think about functions in base R that have to have different behavior for different types of things, this is going to become really problematic. I think the function in base R that does the most different things for the most different types of objects is `print`.

![The slide states that handling more data types makes the function bigger and bigger.](images/00110.jpg)

A growing function is the first problem.

If you were to write `print` with this kind of if-else style, this is what it looks like just for the types of objects in base R that begin with the letter A. That's already not enough to fit on a slide, and I haven't even included the implementations. You can imagine, as you deal with more and more types of things, it's going to get bigger and bigger and bigger.

![The presenter stands beside code that checks for several classes beginning with A. Each branch contains an ellipsis instead of an implementation.](images/00138.jpg)

An if-else version of print.

The other, possibly more important problem is that there's only one person who can add new types of behavior to that function, who can teach that function to handle new types of object, and that's the original author. Again, you can imagine for R Core, if every time someone added a new type of thing, a new class, some code in R itself would have to change, that's obviously going to be a huge, huge hassle. That's the inspiration for OO programming in R.

![The slide states that only the function’s author can add new types.](images/00160.jpg)

A second problem with the function.

But there are already two types of OO systems in R. How does R7 fit in? First of all, we have S3, or mama bear. S3 has its name because it was the OOP system developed for the third version of the S programming language. It really is the simplest OOP system that could possibly work. It works mostly on conventions. It doesn't have a lot of structure, and it works great, but it's very, very simple.

![A fairy-tale illustration shows three different-sized bears gathered around a table.](images/00200.jpg)

The three bears introduce an analogy for R’s object-oriented systems.

![An S3 label appears above the medium-sized bear, illustrating the speaker’s comparison.](images/00208.jpg)

S3 is represented by mama bear.

A few years later, as a reaction to S3, along came papa bear, or S4. S4 is very strict, very rigorous. You get a lot more guarantees, but it's also a lot more complicated and a lot more work. S4 is so-called because it was designed for the fourth version of the S programming language.

![An S4 label appears above the largest bear, alongside the S3 label above the medium-sized bear.](images/00242.jpg)

S4 joins the analogy as papa bear.

Now we've been working on this tool called R7, where we want to try and be like baby bear. We want to be just right. We want to strike the right balance between complexity and power. We're calling it R7 because it's hopefully like 3 + 4, the best parts of S3 and S4, and it's designed for R, not for backward compatibility with S.

![R7 labels the smallest bear, and the slide adds “R7 = S3 + S4,” illustrating the goal of combining the best parts of both systems.](images/00277.jpg)

R7 completes the three-bears analogy.

## Defining a generic and its methods

What would it look like if we were going to implement this bizarro function in R7? The first thing we're going to have to do is load the R7 package. This is probably temporary. Currently R7 is just a package on GitHub. Hopefully in a few months it'll become a package on CRAN. But the long-term goal is to get it into R itself, so this is not an additional dependency. This is something that's built into R.

![The slide shows `library(R7)` with a callout saying “For now!”, indicating that loading the package is expected to be temporary.](images/00284.jpg)

Loading R7 for the example.

![The slide still shows `library(R7)` and the “For now!” callout as the speaker discusses plans to incorporate R7 into R.](images/00291.jpg)

R7 as a package dependency.

But for now we're going to load that package. Then we're going to create a generic. A generic is a special type of function whose behavior depends on the type of one or more of the arguments.

![Below `library(R7)`, the slide adds `bizarro <- new_generic("bizarro", "x")`.](images/00321.jpg)

Creating the bizarro generic.

Here we're defining a new generic and, crazily enough, we're going to use a function called `new_generic` to do that. We're going to give that function the name of the generic, `bizarro`, and we're also going to store that result in a variable called `bizarro`. That is going to be our generic. It's a little bit unfortunate that we've got to have this repetition here with saying `bizarro` twice. We considered a number of ways to work around this and decided that the least worst solution was this little bit of repetition.

There's one other argument here, and that is the name of the argument that's going to be used for dispatch. Dispatch is the process of finding the implementation given the type of the argument. This generic doesn't really do anything. There's no code here, right? There's no implementation, but it defines the shape of what this function is going to look like. If we want to add implementation, what we have to do is define methods.

![Callouts label `"bizarro"` as the generic’s name and `"x"` as the argument used for dispatch. The result is assigned to `bizarro`.](images/00373.jpg)

Arguments to `new_generic`.

![The slide contrasts a hand-written numeric check with an R7 method: both implementations return -x.](images/00379.jpg)

Defining a numeric method for bizarro.

If we go back to that bizarro function, look at that first if block, `if (is_numeric(x))`. What we're going to do now instead of an if block is we're going to define a method. We're going to define that method with the `method` function. The first argument to the method is the generic, and the second argument to the generic is the type of object we want to provide an implementation or a method for.

![Callouts identify bizarro as the generic and class_numeric as the object type in method(bizarro, class_numeric).](images/00402.jpg)

The arguments to method().

Here we're going to use a built-in class. Numeric vectors are something that come built into R, something that R7 is going to provide for you. Then we provide the implementation, which is exactly the same as before. The implementation has not changed, but the way we get to that implementation—instead of having a bunch of if-else statements, we're going to use this method lookup.

![A new callout highlights that both the original if block and the R7 method use -x; only the way the implementation is selected changes.](images/00425.jpg)

The numeric implementation stays the same.

If we work through the other methods, the logical, exactly the same thing. Instead of testing `is.logical`, we say we're defining a method for the `bizarro` generic with a logical class. Same thing for character, and so on.

![The slide replaces the is.logical(x) check with method(bizarro, class_logical). Both versions return !x.](images/00441.jpg)

Defining the logical method.

Once we've done that, the generic is going to work exactly the same way as our original function. Nothing's going to differ there, except that when we call it with some type of object we haven't provided a method for, we're going to get a slightly different error message, because the R7 system is going to say, well, I can't find a method for an object that's a function.

![bizarro(1) returns -1 and bizarro(TRUE) returns FALSE. Calling bizarro(mean) produces an error because no method exists for a function object.](images/00447.jpg)

Testing the bizarro generic.

![The output identifies bizarro as an R7 generic and lists four methods: integer, double, character, and logical. The numeric method appears as separate integer and double methods.](images/00467.jpg)

Printing the R7 generic.

If we print that generic, we can see that this is an R7 generic that has a bunch of methods. If you're paying attention, you might notice that there are four methods there, but I only defined three methods. That's because the numeric class is a little bit of a fiction. In R there isn't really such a thing as a numeric vector. A numeric vector is either an integer vector or a double vector, and that's what you can see in this class.

You've probably seen a similar thing if you've ever printed an S3 generic. But this is what an S3 generic looks like. If you've ever been hunting for the source code for a function and you see this weird `UseMethod` call, that tells you you're dealing with an S3 generic.

![Printing the hypothetical S3 version of bizarro shows a function containing UseMethod("bizarro"), rather than a list of methods.](images/00505.jpg)

An S3 generic for comparison.

One of the things we've tried to do with R7 is to be a little bit more helpful. When you look at a generic, it's going to tell you, hey, this is a generic and these are the methods that I know about. Those four methods there, which look like function calls, are function calls, and if you copy and paste that code into your console, you'll see the implementation of each of those methods.

## Classes and properties

There are two parts to object-oriented programming systems in R: generics, generic functions which define behavior, and classes which define data. I've shown you generics, and now I want to show you a little bit about what classes in R7 look like.

![A slide contrasts generics, which define behaviour, with classes, which define data.](images/00551.jpg)

The two parts of an object-oriented system.

I'm going to create a new class. Surprise, surprise, I'm going to use a function called `new_class` to do that. I'm going to call it a range class. Again, I'm going to assign the result of that function to an object with the same name as the class, and that is going to produce what we call the constructor function. This is both a definition of the class and the thing you're going to use to create instances or objects of that class.

![Code assigns new_class("range", properties = list(start = class_numeric, end = class_numeric)) to range.](images/00563.jpg)

Creating a range class in R7.

![Callouts identify range on the left of the assignment as the constructor function and "range" inside new_class() as the class name.](images/00573.jpg)

The range constructor and class name.

This class has some properties. Properties are the data that an object possesses. If you've used S3 before, this is the same as attributes. If you've used S4, these are the same as slots.

![Additional callouts label end as a property name and class_numeric as its type; start has the same type.](images/00592.jpg)

Properties of the range class.

These are the data that every object of this range class is going to possess. Everyone is going to have a start property and an end property that are both numeric vectors. Now that we've created that class constructor, we can create range objects by calling that function.

![The constructor creates x with start 1 and end 10. Printing x shows both numeric properties; the slide also demonstrates @ access and a type error when assigning a character to end.](images/00611.jpg)

Creating and inspecting a range object.

![The slide shows x@start and assigns 20 to x@end. Assigning "x" to end instead produces an error because the property must be a double.](images/00617.jpg)

Accessing range properties with @.

We can print it. We get some information about the data that's in it, and we get this hint that maybe we can access the values inside that object with the `@` symbol. If you've ever used S4 before, that's the way you extract data out of objects in S4, with `@`, and R7 takes that.

You can get values, you can set values, but R7 has got some built-in safety rails so that if you try and assign a character vector to that `x` property that we said had to be numeric, you're going to get an error. But that doesn't protect you against every possible error or every possible way you might create an invalid object, because you might say, well, I want to have a range object where the start is always less than the end. There's currently nothing stopping me from creating invalid ranges by using a larger start than an end.

![The constructor accepts start 10 and end 1 and prints both values, illustrating that numeric types alone do not enforce their ordering.](images/00664.jpg)

A range with reversed endpoints.

You can resolve that in R7 by providing something called a validator. A validator is a function that takes an object and either says all is well or it returns a message telling you what is wrong with that object. Once you supply a validator, that is going to ensure that every instance of that object has to be valid.

![The validator checks that start and end each have length one and that end is greater than or equal to start, returning a message if a check fails.](images/00676.jpg)

Adding a range validator.

It's R; it's still possible to create an invalid object, but you've got to jump through some hoops to do that. This is a really valuable property because this means that if you have a range object, you know that start is always going to be less than end. You know that these conditions are true, which is really useful.

![The validator checks that start and end each have length one and that end is greater than or equal to start, returning a message for the first failed check.](images/00709.jpg)

Validating an R7 range object.

Another really cool thing you can do is you can make properties that aren't data, that are computed on demand. They behave exactly as if there was some data behind them, but you can do anything you want inside these properties. These work a little bit like active bindings, if you've used those before. But this is a really important aspect of R7, which I'll come back to a little bit later.

![The range class defines length with a getter that computes end minus start on demand.](images/00725.jpg)

A dynamic property in an R7 class.

## How R7 compares with S3 and S4

That's R7 in a nutshell. But how does it compare to S3 and S4? I think if we're going to compare OO systems, it's good to think about what's the complexity, how hard it is to use, and what's the payoff.

S3 has a very low complexity. It's very simple, and the payoff is relatively low. S4, the payoff is much higher, but the complexity is also much higher. Our goal with R7 is to create something that's just a little bit more complex than S3 but has almost all of the features, all of the payoff of S4.

![A payoff-versus-complexity diagram places S3 at low complexity and low payoff, and S4 at high complexity and high payoff.](images/00779.jpg)

Comparing S3 and S4.

![R7 appears near S3 on the complexity axis but higher on the payoff axis, approaching S4's payoff.](images/00785.jpg)

Adding R7 to the comparison.

Whenever I hear about someone trying to solve a problem where there's two existing solutions by creating a third solution, I always think of this xkcd comic. We really want to avoid this with R7. We don't want to make the whole problem more complicated by now giving people three possible choices of object-oriented programming instead of the two that are baked into base R, not to mention the five or six other packages on CRAN that have other object-oriented programming systems.

![Fourteen competing standards prompt a proposal for one universal standard; the result is fifteen competing standards. The comic illustrates the problem R7 aims to avoid.](images/00804.jpg)

An xkcd comic about competing standards.

How are we going to do that? First of all, this is a team effort. The R Consortium working group on object-oriented programming—it's a mouthful—includes representatives from R Core, from Bioconductor, from rOpenSci, from RStudio, the tidyverse, and the general R community. This is not an effort to solve the problems of just a small group of people, but this is an effort to solve the problems faced by a large proportion of the R community.

![The slide lists R Core, Bioconductor, rOpenSci, RStudio/tidyverse, and other community members as participants.](images/00832.jpg)

R7 is a team effort.

Next, we're trying to take what we believe to be the best parts of S4 and keep them, and that's the formal definition of classes, so when you get an object of a specific type, you know a bunch about it right off the bat. That `@` helper, which gives you a useful error message if you try to extract something that does not exist. R7 also provides multiple dispatch when needed, which is really important for, for example, arithmetic operations, where you need to choose the implementation based on the left-hand side and the right-hand side of addition. Finally, we have this validator function, which allows us to apply additional conditions to make sure our objects are valid.

![The slide lists formal class definitions, the @ field-extraction helper, multiple dispatch where needed, and a validator.](images/00865.jpg)

Features R7 draws from S4.

We've tried to do that while keeping R7 100% backward compatible with S3. If you have an existing S3 class, you can convert it to R7 in such a way that everyone who uses that object as if it's an R7 object gets all of these new goodies, but no existing code breaks. One of the ways we've done this is a little weird in terms of the spectrum of object-oriented programming systems in other environments.

![An R code example defines an rle class with class_list as its parent and a constructor that creates an object containing lengths and values.](images/00910.jpg)

Backward compatibility with S3.

![A person class defines first_name and a dynamic firstName property. Its getter and setter warn that firstName is deprecated and redirect access to first_name.](images/00927.jpg)

R7 embraces data access.

One of the core precepts of OO programming is normally encapsulation, and that means only the person who writes a class can access the data inside that class. This is, I think, a really good idea in 99% of programming languages, but it doesn't really work in R because the people who use R are data scientists, and they want that data inside that object, and they will do whatever it takes to get that data if they want it.

![The same person class example shows how direct access to the old firstName property can continue to work while warning users to switch to first_name.](images/00953.jpg)

A dynamic property preserves access to renamed data.

S4 tried to protect people from this: as a user, you're not really supposed to use the `@` symbol. You're always supposed to use an accessor function, but it didn't really work. People want that data.

Rather than trying to fight this very natural tendency, R7 accepts it while giving you the ability to change the internals of your class if you need to with these dynamic properties. If you have to, you can change the internal implementation, you can deprecate properties inside your object, and still have existing code work, which is a really important property to allow code to evolve over time.

![A pizza generic calls lowercase r7_dispatch(); the resulting error says the function must contain a call to R7_dispatch(), with a capital R.](images/01015.jpg)

A helpful error in an R7 generic.

Finally, we've tried to dig a pit of success with thoughtful function names, argument names, documentation, and errors. Hopefully after you've used it a little bit, you can start to guess what the code you need is, and if that guess is slightly wrong, you will get useful feedback that points you in the right direction.

![The slide gives the project site, https://rconsortium.github.io/OOP-WG/, and the installation command remotes::install_github("rconsortium/OOP-WG"). It asks what does not work or make sense and links to the slides at https://speakerdeck.com/hadley/r7-a-first-look.](images/01041.jpg)

Try R7 and share feedback.

I'd really appreciate it if you would try out R7. As I said, it's currently a GitHub package, which you can install pretty easily if you want. We'd love to know not just what doesn't work or how it doesn't help you solve your problems, but we also want to know what doesn't make sense, what don't you understand, where are the problems in the documentation, where are the problems in the error messages, so that we can do better and that we can make R7 just right.

Thank you.
