# I sold my family secrets and all I got was $15

Good evening, everyone. My name's Hadley Wickham, as Derek said, and I'm going to tell you about how I sold my family secrets and all I got was $15.

The story starts with my family secrets, which are a set of recipes from my mother, handed down from her mother, and so on back to the beginning of history. These were all collected in a series of loose-leaf notebooks, and when I was about 15, I began putting them into an Access database, as that was something I was interested in at the time.

Fast forward a couple of years, become interested in websites, so I built us a recipe website so our far-flung family can access the recipes wherever they are. You can tell it's a Rails website because we've got the obligatory live search box there.

After that had been up for a couple of months, I thought, let's look at the web statistics. I'd only told my family about it, so I was interested to see how much they were using it. I was really surprised to find out we were getting 400 or 500 hits a day.

We thought, let's make some money, let's put Google Ads, and here is what we were hoping to earn. You might guess from the title of the talk that we didn't quite get to the stack of dollar bills, but I think we've got some interesting ads coming up. Here's the most interesting one that appears: lose 20 lb in 6 weeks. Hopefully, if you're making a big cake, then you can know how to lose all that weight as well.

## Search engine optimisation

Once we had got these ads up, I had some incentive to improve the website and to try and get more money coming in. The first thing I tried was some basic search engine optimization to increase the number of visitors to the site. I was interested to put into practice some of the things I'd been reading about for a while.

The first thing I did was change the URL. First of all, it started off with a slash and then the ID number of the recipe, and I added onto that the name of the recipe as well. Hopefully Google would rank those higher as well. Unfortunately, Google didn't notice for a while, so I tried waiting and I tried using sitemaps, but in the end, I had to manually go in and tell Google using HTTP redirects that these are the new URLs for the website.

What difference did that make? Qualitatively, it made a big difference. For pretty much every recipe I tried, it looked like we'd moved up the search rankings a lot.

Quantitatively was a bit of a different story. Going to show you here a plot of my earnings. Here you can see the princely sum of a dollar a day, and this is after Google hit the new URL. You can see a massive increase in our earnings there.

## Building community

The next thing I thought I'd try would be building community. Perhaps if I can attract more people, at least I can get the same people coming back again and again. Being pretty lazy, I tried the simplest thing I could think of using this website, JS-Kit. It provides JavaScript comments for your page. All you need to do is add a single line of JavaScript, and it puts quite a nice little comment engine on each of your pages.

I don't think it's served to build community much, but it certainly provides some humorous examples. Someone tried making Russian fudge and they ruined their gold-handled pot. Pretty sad story there.

Also, some helpful person decided to go through our vegetarian recipes and make sure they were all vegetarian. We're not really strict vegetarians, so a lot of them had chicken stock. This helpful person anonymously told us that they weren't all vegetarian. Thanks, anonymous commenter.

## Regional differences?

One last thing I wanted to investigate: it's a .co.nz domain name, and I was interested in, is that going to make the site rank higher when we search through google.co.nz? I'm going to start off with a fairly generic search. If we look at banana cake on google.com, you can see my recipes website doesn't appear anywhere on the front page, and you've got to go through about the fifth page before you find a banana cake recipe.

However, when you search on google.co.nz, we're up here at number four. These regional search engines, these regional Google varieties really do make a huge difference in your ranking. I think in this case, it's pretty appropriate because most of these recipes are New Zealand recipes.

In conclusion, I sold my priceless family secrets and all I got was $15. I'm hoping that all of you can visit the recipe website now and perhaps generate some more income for me.

I'd like to conclude with this quote from Woodrow Wilson on the difficulties of making a short talk. It's been really fun preparing for this, but it really has been a lot of work. Thank you.
