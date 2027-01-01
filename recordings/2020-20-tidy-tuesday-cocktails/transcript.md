# 20 tidy tuesday cocktails

Hey everyone, since this week's TidyTuesday was about cocktails and I like cocktails, I thought I'd have a go at doing it. I'm going to spend about 30 minutes on this. I'm going to talk along as I do it.

Done basically zero preparation. You can see all I have here is one RStudio instance. I've created this new project and I've downloaded the Boston cocktails dataset from this week, and that's everything I've done. I'm going to have a little bit of an explore and talk it out loud as I go.

I love the tidyverse. I think the only thing to notice here is that I'm going to be using the latest development version of dplyr, so if I do anything with dplyr that you haven't seen before, that's probably because it's very new. This is the version of dplyr that's going to be released as 1.0.0, hopefully on Friday.

Let's get started. Let's load the data in and take a quick look. It looks like each cocktail has a row for each ingredient. Let's take a look at how many cocktails there are in total. It looks like there are about 990 cocktails here.

I also noticed that there's a row ID here. Is that the same as the name? Looks like it. Let's double-check that. How can I tell if there's a one-to-one relationship between name and row ID?

Feel like there's probably some simple way to make sure that there's no duplicate names. Oh, let's twist this around. I want to group by row. Let's group by name, summarise IDs in distinct row ID, and then I want to filter where IDs is greater than one.

That was checking that the name and row ID are basically synonymous. Every cocktail I can identify by its name, and that means I can ignore the row ID in the future.

Let's take a look. Now that I've done that, let's have a look at how many ingredients each cocktail has. One little trick here is I'm going to count this count. I've counted up. This tells me the number of rows for each name, and now I want to count how many rows in here have five ingredients. I can count that again.

This is interesting. There are 31 cocktails with one ingredient. Not entirely sure that that is a cocktail. Let's take a look at that.

Oh, this tells me the name of them. Slightly better way to do this would be group by name and then filter to find each cocktail that has only one name in it. Brandy and soda, vodka and tonic, vodka and apple juice, stone.

Interestingly, I'd say this is suggesting that these ingredients only contain the alcoholic ingredients, like a brandy and soda or a highball. These must probably have other ingredients that are not listed in this, so we'll have to bear that in mind. I'll make a little comment here: these one-ingredient cocktails suggest that non-alcoholic ingredients.

Then let's take a look at some of these six-ingredient cocktails. Not crazy. What did I do here? Let's make a few notes. Name and row ID equivalent? Yes, they are. And then we'll say how ingredients in each cocktail.

We probably should have a look at these two-ingredient cocktails too because, by and large, most cocktails have three ingredients and that is a minimum. This is interesting. A Caribbean champagne, which you would assume involves champagne here, just has light rum and crème de banane, and in total that's a 1/2 oz, which should be a rather small cocktail.

Probably the cocktails with less than three ingredients have other stuff in. I guess the other way to look at that would be look at the total volume of each cocktail. How big is each cocktail?

To do that, we're going to need to parse this measure column. It looks like that is just a number, a space, and then a unit. It looks like most of these are ounces, so I could count measure and sort that. It certainly looks like most of them are ounces. We've got one that's 4 glass, 1 and 1/4 oz, etc.

Let's take a first pass at this using `separate` from tidyr. We want to separate the measure column into the amount and unit, and we're going to separate by space. If I do that, I get a bunch of warnings saying that some had additional pieces, which we expect.

I never quite remember what the arguments do here, but I think that is the `extra` argument and any extra pieces, I think I want to merge. Let's try that. Maybe that won't quite work, but it'll get us some way there.

That didn't quite work because I wanted to merge it from the other direction. Is there some way to do that? Does not look like it. How else could we do this?

One thing we could do is switch from `separate` to `extract`. `extract` takes a regular expression. It's going to be a little bit harder to wrangle. I'm going to do this in a couple of pieces.

Let's stick with `separate`. Let's leave it as is and then count what we have in units. Some of these involve bottles, dashes. This problem is like 1 and 1/2, 1 and 1/4, 1 and 2/3, etc. And we've got fresh glass ounces. Splashes and dashes.

Maybe what we should do is filter it to find only those that have ounces in them because it looks like that's going to be most of them. Since I'm caring about the main volume, it doesn't matter if you've got a splash or a dash. A slice is probably a garnish. A teaspoon doesn't make much difference.

Let's first focus in on all of the ones that have ounces and then let's add a new variable which we'll call `ounces`. `parse_number` isn't going to work. I'm going to use `str_replace` and strip off that `oz` from measure, replace that with nothing. That looks good, so let's count that to see that we're heading in the right direction.

That looks pretty good. Now I want to turn these into actual numbers. I also notice that's 24 oz. That's going to be an interesting cocktail.

I think let's do some little trick where we do a few replacements. Let's replace 1/2 with 0.5. Now I want to replace `oz` like this. 0.5. And then let's do a quarter with 0.25 and 3/4 with 0.75.

There's probably some that didn't work. Oh, we want to optionally place a space in front of them. 75. We've got 2/3 and 1/3 left. You can see I'm doing a bunch of copying and pasting here. I think that's a fine way to begin.

Now let's do it like this. We want to get those zeros off. I try to hack these strings together so I get something that looks like a number. And then I can do `as.numeric` and I get a little warning about some NAs introduced by coercion. I wonder what that is. I bet it's this one which has an extra space there.

I could add another. Again, I'm hacking this together, and it made it go away. A little concerned about why it's still a character. There we go.

What did I do? I made a bunch of hacky regular expressions that replaced a possible space followed by 1/2 with 0.5, did that for a quarter, 3/4 needed an extra hack, 1/3, 2/3. If I was doing this in a real analysis, I'd probably spend a little bit more time thinking if there's some more elegant way of doing this, but then I'd probably extract this into a function so I could start to test it a little bit more easily. But this seems to look fairly good.

Let's call this `sizes` and then let's take a look at some of those suspicious sizes, filter `sizes`. Anything bigger than 4 oz—3 oz, to be honest—is kind of suspicious. 5 oz of fresh mint leaves, that's kind of odd.

Here we do have some that have non-alcoholic ingredients: grapefruit juice, cold water, water. This is almost certainly a misprint, 4 oz of Angostura bitters. That is something you normally put a couple of dashes in. That's probably a mistake. Hot tea, interesting. Grapefruit juice.

These kind of look plausible. Let's look at the ones that are really big. Various make some very large drinks here. Pull this guy out, filter, go back to original cocktails, row ID equals equals. This clearly must be a bulk cocktail because that's a lot of whiskey and tomato juice.

That's very good. What was I going to try and do? I was trying to find out some distribution of the sizes of the cocktails. Let's group by the name and I want to summarise. Let's keep the number of ingredients and then we want the total ounces.

Let's check that that looks good. Let's take a look at that and ggplot total size. Going to do a histogram, so put ounces on the x-axis, `geom_histogram`. And there's total size filter. Typically a cocktail would be normally about 4 oz.

Anything over 20 is certainly suspicious. It looks like we've got two there: that Bloody Scotchman we saw before, and a punch, which is often made in bigger quantities. Let's filter those out, redraw a histogram. That looks a little better.

Let's set the bin width to an ounce, make it 1/2 an ounce. Try a quarter ounce. That's certainly too small. Whenever you see this sort of sawtooth pattern in your histogram, that's a pretty good sign you made your bin width too small and there's some observations that have a higher resolution than others.

Let's stick with a bin width of 0.5. You can see we've got a lot of large cocktails here. Let's see. Total size filter, let's do anything bigger than 6 oz, and then let's semi-join that back with the original cocktails by name.

That would give me all of the cocktails that are here. Let's take a look. Again, we've got these 5 oz of fresh mint leaves, juices. This one's got a bunch of apple cider, gin, and grapefruit. It looks like most of these involve gin of some sort.

This is unusual. This is bourbon and cold water. I do not think I would call that a cocktail, let alone a cocktail classic. That simply can't be right: an ounce and 1/2 of almond extract. That would be disgusting. 1 oz of ginger ale, wow. 3 oz of bitters.

I think there's clearly quite a lot of data errors in here. Let's find everything with bitters in `ingredient`, `str_detect`, `ingredient`, bitters. That should not be an ounce. That should be probably a dash.

Let's go back up here and let's filter those out as well, with ounces of bitters. This doesn't certainly give me much confidence in the quality of this data. Anyway, let's run that again. Cocktail total sizes, look at our histogram.

I did it the wrong way around, didn't I? I want to say not bitters. That's better. Although I still got a lot of large cocktails. These probably primarily have juice in them, and if there's some way to weed that out.

I guess we could go the other way. Instead of looking at this total size of a cocktail, maybe we could group it by ingredient. We could do the same thing. We don't want the sum. We want the average sizes.

Let's filter it to make sure we've got, I don't know, five. Let's sort it so we see the biggest ones first. Chilled champagne, water, orange juice, cranberry juice, light cream. Again, we've got Peychaud's bitters. Why isn't that filtered out? Is this not case insensitive?

We should make this case insensitive. Rerun that. Let's come back down here. Go. That Peychaud's bitters is gone. Let's show a few more. We've got some nice case sensitivity problems, so let's drop that.

Chilled champagne, water, cranberry juice, light cream, bourbon whiskey, orange juice, fresh orange juice. We could then use this if we wanted to construct some of the non-alcoholic ingredients. Do I want to do that now?

Let's take this off again. Call it NA, non-alcoholic. Well, it's not really non-alcoholic. It's more non-spirit. Chilled champagne, water, orange juice, cranberry juice, light cream, fresh orange juice, orange juice.

Now we could say and filter `ingredient` not in non-spirit. Run through again. Still got a lot of large cocktails because I seem to have missed a lot: cranberry juice, pineapple juice. Well, lime juice I wouldn't count as a mixer. Do this again. Can start to fill. I really should move this up further.

I don't know, I think I've explored this avenue as much as I want to right now. We did a bunch of data cleaning, hacking around to turn the ounces into something numeric, pulling off some of the things that I would not characterize as being the primary ingredients of the cocktails. We still have these cocktails which you'd probably pull out, which make more than one serving. We've got a bunch of other odd-looking cocktails that are surprisingly large.

I'm going to do a little bit of exploration looking at the average size of ingredients, trying to find the ingredients that are weirdest. Actually, this is probably something I should have started off with earlier. What are the primary ingredients? Let's do cocktails, count ingredients, sort equals true.

You can see that if we wanted to really analyze this, there's quite a lot of mismatches here. One way, if we wanted to standardize this, we could create a tibble with name and standard name: fresh lemon juice, lemon juice. Actually, I guess I should match the case of what's in there. No, it'd be better to do something like this. We should do this to lower. There we go, that's a little better.

Juice of a lemon should also be lemon juice, simple syrup, light rum, fresh lime juice, lime juice, lemon juice, egg white. I'm not going to do this too much. Standard. Let's run that. Now I want to somehow replace these.

I wonder if I could use—there's a new function in dplyr 1.0.0 called `rows_update()`. I think I could do this. Let's see if I can do this. Cocktails, I want to select out the name, the row ID, and the ingredient.

Actually, I'm going to rename this to ingredient. I'm also going to—well, this isn't a great place to do it, but make these all lowercase to make my life a little easier. Then I only want to find the ones that have a match. Right join on the standard ingredients, standard name. Then I want to rename—let's do this.

What I have now is a dataset of changes that I want to apply. Row ID and ingredient number identify which row I want to modify, and then I want to change the ingredient in that. I'm going to call this ingredient changes. Then I want to do cocktails, `rows_update()`, ingredient changes. Got to run that.

Key values are not unique. That's strange. Cocktails, count row ID, ingredient number, filter `n` is greater than one. I forgot to supply which variables I want to join by, which variables I want to key by or use to combine these two data frames. I want to use row ID and ingredient number.

I could verify that it's worked by recounting the ingredients. You can see now I've got just lemon juice and just lime juice, so that's nice. Let's look at the top 20. Now I could see if there's any more. We've got juice of a lime, juice of a lime. We're going to call that lime juice too.

Run that, run that, run that again. Juice of a lime is gone. We've got more lime juices. Brandy. I could keep peeling this back more and more and more to standardize this still further. Bitters, like if you're using bitters, that probably means Angostura bitters. Combine those together.

What am I doing here? I've got a data frame that I'm using to do a little bit of data cleaning. On the left-hand side, I've got this variable as it appears in the data as is. On the right-hand side, I've got what I want to standardize it to.

Then I'm going to use this new `rows_update()` function. I do that first by generating a table that has all of the changes I want to make at once. I do that by selecting out the variables. I've got two variables that identify each row, the row number—there's no reason not to use the name here. That would make it a little easier to see what's going on.

And then the ingredient number, and then this is now the new value. Then I use `rows_update()`, which is going to change that data frame to replace the existing value of ingredient for these specific rows. Then I check that I've done what I've expected using `count()`.

If I was going to keep doing this for a real analysis, I'd do this quite a few more times until I was much happier with the quality of the data. Obviously, in this dataset, we've already seen quite a few data quality issues, so I think if you wanted to do any modeling of this data, you would first have to do a bunch of cleaning up.

The other thing that I think is missing, maybe we can get to it if there's a cocktails category, is some rough classification of what sort of cocktail is it? Is it a shaken cocktail, a stirred cocktail, like a collins or a fizz? You could start to group these in.

But these categories look pretty terrible, to be honest. These categories, I would say, are by the primary spirit in the drink, which you could determine yourself, of course. That would be another interesting thing to do now, confirm that.

For each cocktail, find which ingredient has the highest ounces and then compare that to its category. But then most of them are in this cocktail classics, which is clearly some kind of catch-all and not terribly interesting. I hope you learned something in that.

I showed off a few new dplyr things because that's top of my head, and I'll put the code up in a link somewhere, which I'll include at the end of this video. Thanks for watching. Bye.
