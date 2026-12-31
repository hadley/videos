# 20 tidy tuesday cocktails

Hey everyone, since this week's TidyTuesday was about cocktails and I like cocktails, I thought I'd have a go at doing it. So I'm going to spend about 30 minutes on this. I'm just going to kind of talk along as I do it.

Done basically zero preparation. You can see all I have here is one RStudio instance. I've created this new project and I've downloaded the Boston cocktails dataset from this week, and that's basically everything I've done. So I'm going to have a little bit of an explore and talk it out loud as I go.

So I love the tidyverse. I think the only thing to notice here is that I'm going to be using the latest development version of dplyr, so if I do anything with dplyr that you haven't seen before, that's probably because it's very, very new. This is the version of dplyr that's going to be released as 1.0.0, hopefully on Friday.

So let's get started. Let's load the data in and take a quick look. So it looks like each cocktail has a row for each ingredient. So let's just take a look at how many cocktails there are in total. So it looks like there are about 990 cocktails here.

So I also noticed that there's a row ID here. Is that the same as the name? Looks like it. Let's just double-check that. And how can I tell if there's a one-to-one relationship between name and row ID?

Feel like there's probably some simple way to make sure that there's no duplicate names. Oh, okay, let's twist this around. I want to group by row. Let's group by name, summarise IDs in distinct row ID, and then I want to filter where IDs is greater than one.

Okay, so that was just checking that the name and row ID are basically synonymous. So every cocktail I can identify by its name, and that means I can ignore the row ID in the future.

Okay, so let's take a look. Now that I've done that, let's just have a look at how many ingredients each cocktail has. So one little trick here is I'm going to count this count. So I've counted up. This tells me the number of rows for each name, and now I want to count, like, how many rows in here have five ingredients. So I can count that again.

So this is kind of interesting. There are 31 cocktails with one ingredient. Not entirely sure that that is a cocktail. Let's just take a look at that.

Oh, and so this tells me the name of them. Slightly better way to do this would be group by name and then filter to find each cocktail that has only one name in it. So brandy and soda, vodka and tonic, vodka and apple juice, stone.

So interestingly, I'd say this is suggesting that these ingredients only contain the alcoholic ingredients, so like a brandy and soda or a highball. These must probably have other ingredients that are not listed in this, so we'll have to bear that in mind. I'll make a little comment here: these one-ingredient cocktails suggest that non-alcoholic ingredients.

Then let's take a look at some of these six-ingredient cocktails. Okay, not crazy. Okay, so what did I do here? Let's make a few notes. Name and row ID equivalent? Yes, they are. And then we'll say how ingredients in each cocktail.

Okay, we probably should just have a look at these two-ingredient cocktails too because, by and large, most cocktails have three ingredients and that is a minimum. Yeah, so this is interesting. A Caribbean champagne, which you would assume involves champagne here, just has light rum and crème de banane, and in total that's a 1/2 oz, which should be a rather small cocktail.

Okay, so probably the cocktails with less than three ingredients have other stuff in. I guess the other way to look at that would be look at the total volume of each cocktail. So how big is each cocktail?

And so to do that, we're going to need to parse this measure column. Now it looks like that is just a number, a space, and then a unit. It looks like most of these are ounces, so I could just count measure and sort that. So it certainly looks like most of them are ounces. We've got one that's 4 glass, 1 and 1/4 oz, etc.

Okay, so let's take a first pass at this using `separate` from tidyr. So we want to separate the measure column into the amount and unit, and we're going to separate by space. If I do that, I get a bunch of warnings saying that some had additional pieces, which we actually expect.

And I never quite remember what the arguments do here, but I think that is the `extra` argument and any extra pieces, I think I just want to merge. Let's just try that. Maybe that won't quite work, but it'll get us some way there.

Okay, that didn't quite work because I wanted to merge it from the other direction. Is there some way to do that? Does not look like it. So how else could we do this?

So one thing we could do is we could switch from `separate` to `extract`. `extract` takes a regular expression. It's going to be a little bit harder to wrangle. I'm going to do this in a couple of pieces.

Actually, let's just stick with that `separate`. Let's just leave it as is like this and then just count what we have in units. Okay, so some of these involve bottles, dashes. We've got these—this problem is like 1 and 1/2, 1 and 1/4, 1 and 2/3, etc. And we've got fresh glass ounces. So splashes and dashes.

So maybe what we should do is just filter it to find only those that have ounces in them because it looks like that's going to be most of them. And since I'm kind of caring about the main volume, it doesn't really matter if you've got a splash or a dash. A slice is probably a garnish. A teaspoon doesn't make much difference.

So let's just first focus in on all of the ones that have ounces and then let's add a new variable which we'll call `ounces`. `parse_number` isn't going to work. I'm going to use `str_replace` and strip off that `oz` from measure, replace that with nothing. Okay, that looks good, so let's just count that to see that we're heading in the right direction.

Okay, that looks pretty good. So now I want to turn these into actual numbers. So I also notice that's 24 oz. That's going to be an interesting cocktail.

I think let's just do some little trick where we do a few replacements. So let's replace 1/2 with 0.5. Oops, now I want to replace `oz` like this. 0.5. Okay. And then let's do a quarter with 0.25 and 3/4 with 0.75.

There's probably some that didn't work. Oh, we want to optionally place a space in front of them. 75. We've got 2/3 and 1/3 left. So you can see I'm just doing a bunch of copying and pasting here. I think that's a fine way to begin.

And now let's do it like this. We want to get those zeros off. I just try to, like, hack these strings together so I get something that looks like a number. And then I can do `as.numeric` and I get a little warning about some NAs introduced by coercion. I wonder what that is. I bet it's this one which has an extra space there.

So I could just add another. Again, I'm just hacking this together and it made it go away. A little concerned about why is it still a character? Oops. There we go.

Okay, so what did I do? I made a bunch of hacky regular expressions that just replaced a possible space followed by 1/2 with 0.5, did that for a quarter, 3/4 needed an extra hack, 1/3, 2/3. If I was doing this in a real analysis, I'd probably spend a little bit more time thinking if there's some more elegant way of doing this, but then I'd probably extract this into a function so I could start to, like, test it a little bit more easily. But this seems to look fairly good.

So let's just call this `sizes` and then let's just take a look at some of those suspicious sizes, filter `sizes`. Anything, like, bigger than 4 oz—3 oz, to be honest—is kind of suspicious. 5 oz of fresh mint leaves, that's kind of odd.

Okay, so here we do have some that have non-alcoholic ingredients: grapefruit juice, cold water, water. This is almost certainly a misprint, 4 oz of Angostura bitters. That is something you normally put a couple of dashes in. That's probably a mistake. Hot tea, interesting. Grapefruit juice.

So these kind of look plausible. Let's look at the ones that are really big. So various make some very large drinks here. Just pull this guy out, filter, go back to original cocktails, row ID equals equals. This clearly must be a bulk cocktail because that's a lot of whiskey and tomato juice.

Okay, so that's very good. Okay, so what was I going to try and do? I was trying to find out, like, some distribution of the sizes of the cocktails. So let's group by the name and I want to summarise. Let's just keep the number of ingredients and then we want the total ounces.

Let's check that that looks good. Let's just take a look at that and ggplot total size. Just going to do a histogram, so put ounces on the x-axis, `geom_histogram`. And there's just total size filter. So typically a cocktail would be normally about, like, 4 oz.

So anything over 20 is certainly suspicious. So it looks like we've just got two there: that Bloody Scotchman we saw before, and a punch, which is often made in bigger quantities. So let's just filter those out, redraw a histogram. That looks a little better.

Let's set the bin width to an ounce, make it 1/2 an ounce. Try a quarter ounce. That's certainly too small. Whenever you see this sort of sawtooth pattern in your histogram, that's a pretty good sign you made your bin width too small and there's some observations that have a higher resolution than others.

So let's stick with a bin width of 0.5. You can see we've got a lot of large cocktails here. Let's see. So, total size filter, let's just do anything bigger than 6 oz, and then let's semi-join that back with the original cocktails by name.

That would just give me all of the cocktails that are here. Let's just take a look. Again, we've got these 5 oz of fresh mint leaves again, juices. This one's got a bunch of apple cider, gin, and grapefruit. So it looks like most of these involve gin of some sort.

This is unusual. This is bourbon and cold water. I do not think I would call that a cocktail, let alone a cocktail classic. That simply can't be right: an ounce and 1/2 of almond extract. That would be disgusting. 1 oz of ginger ale, wow. 3 oz of bitters.

So I think there's clearly quite a lot of data errors in here. Certainly anything with bitters should not have... Let's just find everything with bitters in `ingredient`, `str_detect`, `ingredient`, bitters. Yeah, that should not be an ounce. That should be probably a dash.

So let's go back up here and let's filter those out as well. Let's make... with ounces of bitters. This doesn't certainly give me much confidence in the quality of this data. Anyway, let's run that again. Cocktail total sizes, look at our histogram.

Oops, I did it the wrong way around, didn't I? I want to say not bitters. Yeah, that's better. Although I still got a lot of large cocktails. These probably primarily have juice in them, and if there's some way to weed that out.

I guess we could go the other way. Instead of looking at this total size of a cocktail, maybe we could group it by ingredient. We could do the same thing. We don't want the sum. We want the average sizes.

Let's just filter it to make sure we've got, I don't know, five. And let's sort it so we see the biggest ones first. Chilled champagne, water, orange juice, cranberry juice, light cream. Again, we've got Peychaud's bitters. Why isn't that filtered out? Is this not case insensitive?

We should make this case insensitive. Rerun that. Let's come back down here. Go. That Peychaud's bitters is gone. Let's just show a few more. And we've got some nice case sensitivity problems, so let's just drop that.

So chilled champagne, water, cranberry juice, light cream, bourbon whiskey, orange juice, fresh orange juice. So we could then use this if we wanted to kind of construct some of the non-alcoholic ingredients. Do I want to do that now?

Let's take this off again. Call it NA, non-alcoholic. Well, actually, it's not really non-alcoholic. It's more non-spirit. Chilled champagne, water, orange juice, cranberry juice, light cream, fresh orange juice, orange juice.

Okay, and now we could say and filter `ingredient` not in non-spirit. Run through again. Still got a lot of large cocktails because I seem to have missed a lot: cranberry juice, pineapple juice. Well, lime juice I wouldn't count as a mixer. Do this again. Can start to fill. I really should move this up further.

So, I don't know, I think I've explored this avenue as much as I want to right now. So we did a bunch of data cleaning, hacking around to turn the ounces into something numeric, pulling off some of the things that I would not characterize as being the primary ingredients of the cocktails. We still have these cocktails which you'd probably pull out, which make more than one serving. We've got a bunch of other odd-looking cocktails that are surprisingly large.

I'm going to do a little bit of exploration just looking at the average size of ingredients, trying to find the ingredients that are weirdest. Actually, this is probably something I should have started off with earlier. What are the primary ingredients? So let's just do cocktails, count ingredients, sort equals true.

Now you can see that if we wanted to really analyze this, there's quite a lot of mismatches here. I mean, one way, if we wanted to standardize this, we could create a tibble with name and standard name: fresh lemon juice, lemon juice. Actually, I guess I should match the case of what's in there. Actually, no, it'd be better to do something like this. We should do this to lower. There we go, that's a little better.

Juice of a lemon should also be lemon juice, simple syrup, light rum, fresh lime juice, lime juice, lemon juice, egg white. Okay, so I'm not going to do this too much. Standard. Let's just run that. And now I want to somehow replace these.

And so I wonder if I could use—there's a new function in dplyr 1.0.0 called `rows_update()`. I think I could do this. So let's just see if I can do this. Cocktails, I want to just select out the name, the row ID, and the ingredient.

Actually, I'm going to rename this to ingredient. I'm also going to—well, this isn't a great place to do it, but make these all lowercase to make my life a little easier. And then I only want to find the ones that have a match. Right join on the standard ingredients, standard name. Then I want to rename—let's just do this.

Okay, so what I have now is basically a dataset of changes that I want to apply. So row ID and ingredient number identify which row I want to modify, and then I want to change the ingredient in that. So I'm going to call this ingredient changes. And then I want to do cocktails, `rows_update()`, ingredient changes. Got to run that.

Key values are not unique. Well, that's strange. So cocktails, count row ID, ingredient number, filter `n` is greater than one. Okay, those are—oh, I forgot to supply which variables I want to join by, which variables I want to key by or use to combine these two data frames. So I want to use row ID and ingredient number.

Now I could verify that it's worked just by recounting the ingredients. And you can see now I've got just lemon juice and just lime juice, so that's nice. And let's just look at the top 20. So now I could see if there's any more. Also we've got juice of a lime, juice of a lime. We're going to call that lime juice too.

Run that, run that, run that again. Juice of a lime is gone. We've got more lime juices. Brandy. And I could keep just peeling this back more and more and more to standardize this still further. Bitters, like if you're just using bitters, that probably just means Angostura bitters. So combine those together.

So what am I doing here? I've got a data frame that I'm using to do a little bit of data cleaning. On the left-hand side, I've got this variable as it appears in the data as is. On the right-hand side, I've got what I want to standardize it to.

And then I'm going to use this new `rows_update()` function. I do that first by generating basically a table that has all of the changes I want to make at once. And so I do that by just selecting out the variables. I've got two variables that identify each row, the row number or the—I could also use—there's no reason actually not to use the name here. That would make it a little easier to see what's going on.

And then the ingredient number, and then this is now the new value. And then I use `rows_update()`, which is going to change that data frame to replace the existing value of ingredient for these specific rows. And then I just check that I've done what I've expected using `count()`.

And then if I was going to keep doing this for a real analysis, I'll do this quite a few more times until I was much happier with the quality of the data. Now obviously in this dataset, we've already seen quite a few data quality issues, so I think if you wanted to do any modeling of this data, you would first have to do a bunch of cleaning up.

The other thing that I think is missing, maybe we can get to it if there's cocktails category, is just some rough classification of what sort of cocktail is it? Is it a shaken cocktail, a stirred cocktail, like a collins or a fizz? So you could start to kind of group these in.

But these categories look pretty terrible, to be honest. These categories, I would say, are just by the primary spirit in the drink, which you could determine yourself, of course. That would be another interesting thing to do now, actually confirm that.

So for each cocktail, find which ingredient has the highest ounces and then compare that to its category. But then most of them are just in this cocktail classics, which is clearly just some kind of catch-all and not terribly interesting. So I hope you learned something in that.

I showed off a few new dplyr things just because that's top of my head, and I'll put the code up in a link somewhere, which I'll include at the end of this video. Thanks for watching. Bye.
