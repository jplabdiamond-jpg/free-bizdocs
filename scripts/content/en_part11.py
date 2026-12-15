# -*- coding: utf-8 -*-
# EN blog batch 11 — 13 articles (Tax x4, Purchasing x4, Industries x5). No duplicate slugs.
# Sample prices in industry articles are illustrative only and labelled as such.
ARTICLES = [

# ---------------- Tax ----------------
{
 "slug":"vat-exempt-vs-zero-rated","tag":"Tax",
 "c1":"#b45309","c2":"#f59e0b","oglabel":"Tax",
 "ogline1":"VAT Exempt vs","ogline2":"Zero-Rated","ogtag":"free invoices, no sign-up",
 "subject":"a calculator, printed receipts and a pen on a light oak desk, soft morning light",
 "title":"VAT Exempt vs Zero-Rated: What's the Difference?",
 "ogtitle":"VAT Exempt vs Zero-Rated",
 "cardh2":"VAT Exempt vs Zero-Rated",
 "carddesc":"Both mean no VAT on the sale, but they work very differently for registration and reclaiming VAT. Here is how to tell them apart and invoice each.",
 "desc":"VAT exempt vs zero-rated explained: how each affects your VAT registration threshold, whether you can reclaim input VAT, how to show each on an invoice, and the out-of-scope category that often gets mixed up with them.",
 "lead":"Zero-rated and exempt sales both end with <strong>no VAT added to the customer's bill</strong>, so they are easy to confuse. But they sit on opposite sides of the VAT system: a zero-rated sale is still a taxable sale (at 0%), while an exempt sale is outside the tax altogether. That difference decides whether you must register, whether you can reclaim VAT on your costs, and how your invoice should read. This guide uses UK rules as the main example, but the same logic applies in most countries with a VAT or GST.",
 "sections":[
  {"h2":"The short answer","html":"""<p>Think of it as a question of whether a sale is <strong>inside or outside</strong> the VAT system:</p>
<ul>
<li><strong>Zero-rated:</strong> the sale is taxable, but the rate is 0%. It counts toward your taxable turnover, you report it on your VAT return, and you can usually <strong>reclaim the VAT</strong> you paid on the costs of making it.</li>
<li><strong>Exempt:</strong> the sale is not taxable at all. It does <strong>not</strong> count toward your VAT taxable turnover, and you generally <strong>cannot reclaim</strong> the VAT on costs that relate to it.</li>
<li><strong>Out of scope:</strong> a third group that is not a supply for VAT purposes in the first place (for example, wages, statutory fees or some grants). It is not "exempt" and not "zero-rated" — it simply isn't part of VAT.</li>
</ul>
<p>So for the customer the price looks the same, but for you the difference can be significant: a business that only makes zero-rated sales may get regular VAT refunds, while a business that only makes exempt sales cannot register for VAT and bears the VAT on its costs.</p>"""},
  {"h2":"Common examples in the UK","html":"""<p>Every country draws its own lists, and the details have many exceptions, so treat these as typical UK examples rather than a full rulebook:</p>
<table>
<thead><tr><th>Zero-rated (0%)</th><th>Exempt (no VAT)</th></tr></thead>
<tbody>
<tr><td>Most everyday food (not catering or hot takeaway)</td><td>Insurance and most financial services</td></tr>
<tr><td>Printed books, newspapers and many e-publications</td><td>Most education and training by eligible bodies</td></tr>
<tr><td>Children's clothing and footwear</td><td>Health services by registered practitioners</td></tr>
<tr><td>Exports of goods outside the UK</td><td>Most residential rent and some land and property sales</td></tr>
<tr><td>Some passenger transport</td><td>Burial and cremation services</td></tr>
</tbody>
</table>
<p>The edges matter. A cold sandwich may be zero-rated while the same sandwich sold hot is standard-rated; a course run by a private trainer may be standard-rated while a similar course from an eligible body is exempt. If your product sits near a boundary, check the official guidance for that specific item before you set up your invoices.</p>"""},
  {"h2":"How each one affects registration","html":"""<p>In the UK you must register for VAT when your <strong>VAT taxable turnover</strong> goes over the registration threshold, which has been <strong>£90,000</strong> since 1 April 2024. The key point is what goes into that figure:</p>
<ul>
<li><strong>Zero-rated sales count</strong> toward taxable turnover, even though no VAT is charged on them.</li>
<li><strong>Exempt sales do not count.</strong> A business that only makes exempt supplies cannot register for VAT, however large it is.</li>
<li><strong>Out-of-scope income does not count</strong> either.</li>
</ul>
<p>That leads to a useful special case: a business whose sales are <strong>wholly or mainly zero-rated</strong> can, in some circumstances, apply to HMRC for exemption from registration. That rarely makes sense, though, because zero-rated businesses are usually the ones that benefit most from being registered — they can reclaim VAT on their costs while charging none.</p>"""},
  {"h2":"Reclaiming VAT on your costs","html":"""<p>This is where the two categories really part ways. Input VAT (the VAT you pay on purchases) can normally be reclaimed only when it relates to <strong>taxable</strong> sales — and zero-rated sales are taxable.</p>
<p>A simple comparison, using illustrative figures:</p>
<table>
<thead><tr><th></th><th>Zero-rated seller</th><th>Exempt seller</th></tr></thead>
<tbody>
<tr><td>VAT paid on costs in a quarter</td><td>£1,200</td><td>£1,200</td></tr>
<tr><td>VAT charged on sales</td><td>£0</td><td>£0</td></tr>
<tr><td>Input VAT reclaimable</td><td>Usually £1,200 (refund)</td><td>Usually nil</td></tr>
<tr><td>Effective cost of that VAT</td><td>Recovered</td><td>Absorbed by the business</td></tr>
</tbody>
</table>
<p>Businesses that make a mix of taxable and exempt sales are <strong>partly exempt</strong>. They must split their input VAT between the two, and normally reclaim only the share that relates to taxable sales. There are de minimis rules that let small amounts of exempt-related VAT be recovered anyway, but the calculation is one to set up carefully, ideally with an accountant.</p>"""},
  {"h2":"How to show each on an invoice","html":"""<p>A UK VAT invoice must show the VAT rate for each item, and if an item is zero-rated or exempt it must be clear that no VAT is charged on it. Do not lump everything together as "0%":</p>
<div class="callout">
<p><strong>Example lines on one invoice</strong></p>
<p>Printed workbook x 10 — £150.00 — VAT 0% (zero-rated) — £0.00</p>
<p>Training session (eligible body) — £400.00 — Exempt — no VAT</p>
<p>Venue hire — £200.00 — VAT 20% — £40.00</p>
<p>Total excluding VAT £750.00 · VAT £40.00 · Total £790.00</p>
</div>
<p>Practical tips:</p>
<ul>
<li>Use a separate line for each item that has a different VAT treatment, so the rate (or "Exempt") is unambiguous.</li>
<li>Label zero-rated lines "0%" or "Zero-rated" and exempt lines "Exempt" — they are reported differently on your return.</li>
<li>If you are not VAT-registered at all, don't show any VAT, and don't describe your sales as "exempt": you are simply not charging VAT. A short line such as "Not registered for VAT" avoids questions.</li>
<li>Keep your VAT number, invoice date and a unique invoice number on every VAT invoice as usual.</li>
</ul>"""},
  {"h2":"Common mistakes to avoid","html":"""<ul>
<li><strong>Treating "exempt" and "zero-rated" as the same thing</strong> in your bookkeeping. They go in different places on the return and change how much input VAT you can recover.</li>
<li><strong>Leaving exempt sales out of your records.</strong> They don't count toward the threshold, but you still need to record them, and partly exempt businesses need them for the input VAT split.</li>
<li><strong>Forgetting zero-rated sales when watching the threshold.</strong> A business selling only zero-rated goods can cross £90,000 of taxable turnover without ever charging VAT.</li>
<li><strong>Reclaiming all input VAT when some sales are exempt.</strong> That can lead to an over-claim that has to be paid back.</li>
<li><strong>Assuming another country's lists match yours.</strong> Something zero-rated in the UK may be standard-rated, reduced-rated or exempt elsewhere.</li>
</ul>"""},
  {"h2":"Quick checklist","html":"""<ul>
<li>Have I confirmed whether each product or service is standard-rated, reduced-rated, zero-rated, exempt or out of scope?</li>
<li>Am I counting zero-rated (but not exempt) sales toward my taxable turnover?</li>
<li>If I make any exempt sales, have I checked whether partial exemption rules apply to my input VAT?</li>
<li>Does each invoice line show its own rate, with "0%" and "Exempt" clearly distinguished?</li>
<li>Have I checked the boundary cases for my items in the official guidance?</li>
</ul>
<p>Once you know the treatment for each line, our free invoice maker lets you set the tax rate per line item and download a clean PDF in your browser — no sign-up needed.</p>"""},
 ],
 "faq":[
  {"q":"Is zero-rated the same as VAT exempt?","a":"No. Zero-rated sales are taxable at 0%, count toward your VAT taxable turnover and usually let you reclaim VAT on related costs. Exempt sales are outside VAT, don't count toward the threshold, and the VAT on related costs generally can't be reclaimed."},
  {"q":"Do zero-rated sales count toward the UK VAT threshold?","a":"Yes. Zero-rated sales are part of VAT taxable turnover, so they count toward the £90,000 registration threshold even though no VAT is charged on them. Exempt sales do not count."},
  {"q":"Can I reclaim VAT if all my sales are exempt?","a":"Generally no. A business that only makes exempt supplies cannot register for VAT, so it cannot reclaim input VAT. Businesses with a mix of taxable and exempt sales may reclaim part of it under the partial exemption rules."},
  {"q":"How do I show an exempt item on an invoice?","a":"Put it on its own line and mark it clearly as exempt, with no VAT charged. Don't simply show it as 0%, because zero-rated and exempt items are treated differently on your VAT return."},
 ],
 "related":[{"href":"/en/invoice","label":"Create an invoice"},{"href":"/en/blog/input-vs-output-vat","label":"Input vs output VAT"},{"href":"/en/blog/uk-vat-invoice-requirements","label":"UK VAT invoice requirements"}],
 "cta_href":"/en/invoice","cta_label":"Create a VAT invoice free",
 "note":"This is general information based mainly on UK VAT rules, not tax advice. Classifications have many exceptions and change over time &mdash; check HMRC guidance (or your own country's tax authority) or ask an accountant about your specific goods and services.",
},
{
 "slug":"how-to-claim-vat-back","tag":"Tax",
 "c1":"#b45309","c2":"#f59e0b","oglabel":"Tax",
 "ogline1":"How to Claim","ogline2":"VAT Back","ogtag":"free invoices, no sign-up",
 "subject":"a neat stack of purchase invoices, a laptop and a calculator on a desk by a window",
 "title":"How to Claim VAT Back on Business Purchases",
 "ogtitle":"How to Claim VAT Back",
 "cardh2":"How to Claim VAT Back",
 "carddesc":"A step-by-step guide to reclaiming VAT on business costs: what you need, what you can't claim, pre-registration purchases and common mistakes.",
 "desc":"How to claim VAT back on business purchases: who can reclaim, the evidence you need, the step-by-step process on your VAT return, what you can't reclaim, purchases made before registration and time limits.",
 "lead":"Once you're VAT-registered, the VAT you pay on business costs — <strong>input VAT</strong> — can usually be deducted from the VAT you charge your customers. Claim it properly and it can make a real difference to your cash flow; claim it carelessly and you risk repaying it with penalties. This guide walks through the process using UK rules as the main example, with notes for other VAT and GST systems.",
 "sections":[
  {"h2":"Who can claim VAT back","html":"""<p>To reclaim VAT you generally need to meet three conditions:</p>
<ol>
<li><strong>You are VAT-registered.</strong> If you are not registered, you cannot reclaim VAT on your costs — it is simply part of what you pay.</li>
<li><strong>The purchase is for your business</strong> and relates to taxable sales (standard, reduced or zero-rated). VAT on costs linked to exempt sales is normally not recoverable.</li>
<li><strong>You have valid evidence</strong>, usually a VAT invoice addressed to your business.</li>
</ol>
<p>If you use the UK <strong>Flat Rate Scheme</strong>, the rules are different: you generally can't reclaim VAT on purchases, except on certain capital assets costing more than £2,000 including VAT. Check which scheme you are on before you start claiming.</p>"""},
  {"h2":"Step by step: how to reclaim","html":"""<ol>
<li><strong>Collect a valid VAT invoice for every purchase.</strong> It should show the supplier's name, address and VAT number, an invoice number and date, a description of what was supplied, the amount excluding VAT, the VAT rate and the VAT charged. For smaller purchases (under £250 including VAT in the UK) a simplified invoice or till receipt showing the supplier's VAT number is usually enough.</li>
<li><strong>Check the purchase is a business cost.</strong> If something is used partly for private purposes, you can only reclaim the business share.</li>
<li><strong>Record the net amount and the VAT separately</strong> in your bookkeeping, against the date of the invoice (or the date you paid it, if you use cash accounting).</li>
<li><strong>Add up the input VAT for the period.</strong> In the UK this total goes in <strong>Box 4</strong> of your VAT return ("VAT reclaimed on purchases").</li>
<li><strong>Submit the return.</strong> Your output VAT minus your input VAT is what you pay; if input VAT is higher, HMRC owes you a repayment. UK returns are filed through Making Tax Digital compatible software.</li>
<li><strong>Keep the records.</strong> Hold on to the invoices and calculations — in the UK, VAT records are normally kept for at least six years.</li>
</ol>
<div class="callout">
<p><strong>Worked example (illustrative figures)</strong></p>
<p>VAT charged on your sales this quarter (output VAT): £3,000</p>
<p>VAT on business purchases with valid invoices (input VAT): £1,150</p>
<p>VAT to pay = £3,000 − £1,150 = £1,850</p>
</div>"""},
  {"h2":"What you usually can't claim","html":"""<p>Some VAT is "blocked" even when you have a perfect invoice. Typical UK examples:</p>
<ul>
<li><strong>Business entertainment</strong> of clients and suppliers (staff entertainment is treated differently).</li>
<li><strong>Buying a car</strong>, unless it is used exclusively for business and not available for private use (vans and commercial vehicles follow normal rules).</li>
<li><strong>Private or personal use</strong> — only the business portion of mixed-use items is reclaimable.</li>
<li><strong>Costs relating to exempt sales</strong>, subject to the partial exemption rules.</li>
<li><strong>Purchases with no valid VAT invoice</strong>, or invoices addressed to someone else.</li>
<li><strong>VAT that was charged wrongly</strong> by a supplier who isn't VAT-registered. Ask them for a corrected invoice instead.</li>
</ul>
<p><strong>Apportioning mixed-use costs.</strong> When something is used for both business and private purposes — a phone contract, home broadband, a laptop the family also uses — reclaim only the business share and keep a note of how you worked it out. For example, if you estimate a phone is used 70% for business, and the bill shows £30 of VAT, you would reclaim £21. Use a fair, consistent method you could explain if asked, and revisit it if your usage changes.</p>
<p>Fuel used partly privately has its own rules (for example, a fuel scale charge), so check the guidance or ask an accountant before claiming it.</p>"""},
  {"h2":"Purchases made before you registered","html":"""<p>You can often reclaim VAT on costs from before your registration date, which helps new businesses that bought equipment or stock before reaching the threshold. Under UK rules:</p>
<table>
<thead><tr><th>Type of purchase</th><th>How far back</th><th>Condition</th></tr></thead>
<tbody>
<tr><td>Goods (equipment, stock)</td><td>Up to 4 years</td><td>You still have them, or they were used to make goods you still have</td></tr>
<tr><td>Services (advice, software, design)</td><td>Up to 6 months</td><td>They relate to your business</td></tr>
</tbody>
</table>
<p>These are claimed on your <strong>first VAT return</strong>. You still need the original VAT invoices, so keep paperwork from day one even before you register.</p>"""},
  {"h2":"Time limits and corrections","html":"""<p>If you forgot to claim VAT on a purchase, you can generally include it on a later return. In the UK the usual time limit for claiming input VAT is <strong>four years</strong> from the due date of the return for the period in which you should have claimed it.</p>
<p>If you discover you over-claimed, correct it: small errors can usually be adjusted on your next return, while larger ones have to be reported to HMRC separately. Either way, fix it promptly — penalties are typically lower for errors you disclose yourself.</p>"""},
  {"h2":"Outside the UK","html":"""<p>The same principle applies in most VAT and GST countries, with local differences:</p>
<ul>
<li><strong>Australia:</strong> GST-registered businesses claim <strong>GST credits</strong> on their BAS. You generally need a tax invoice for purchases over A$82.50 including GST.</li>
<li><strong>Other VAT countries:</strong> input tax is usually deducted on the periodic VAT return, with rules on blocked costs and evidence that vary by country.</li>
<li><strong>Foreign VAT:</strong> VAT you paid in another country can't go on your home return. Some countries offer a separate refund procedure for overseas businesses; others don't.</li>
</ul>"""},
  {"h2":"Common mistakes and a checklist","html":"""<p>Mistakes that often trigger repayments:</p>
<ul>
<li>Claiming from bank statements or card slips instead of VAT invoices.</li>
<li>Claiming the full VAT on items that are partly private.</li>
<li>Claiming twice — once on a pro forma and again on the final invoice. Only the final VAT invoice counts.</li>
<li>Claiming VAT on business entertainment.</li>
</ul>
<p>Before each return, check:</p>
<ul>
<li>Every claim has a valid VAT invoice addressed to the business.</li>
<li>Mixed-use costs are apportioned.</li>
<li>Blocked items are excluded.</li>
<li>Pre-registration claims are within the time limits.</li>
<li>Records are saved where you can find them later.</li>
</ul>
<p>Good records start with good invoices on both sides. If you are on the selling end, our free invoice maker produces clear VAT invoices your customers can claim from.</p>"""},
 ],
 "faq":[
  {"q":"Can I claim VAT back if I'm not VAT-registered?","a":"Generally no. Only VAT-registered businesses can reclaim input VAT. If you are not registered, VAT is part of the cost of your purchases."},
  {"q":"Do I need a VAT invoice to reclaim VAT?","a":"Yes, in almost all cases you need a valid VAT invoice addressed to your business. In the UK, purchases under 250 pounds including VAT can usually be supported by a simplified invoice showing the supplier's VAT number."},
  {"q":"Can I reclaim VAT on things I bought before registering?","a":"Often yes. Under UK rules you can usually reclaim VAT on goods bought up to four years before registration if you still have them, and on services bought up to six months before. Claim them on your first VAT return."},
  {"q":"What if I forgot to claim VAT on a purchase?","a":"You can usually add it to a later VAT return. In the UK the general time limit is four years from the due date of the return for the period when you should have claimed."},
 ],
 "related":[{"href":"/en/blog/input-vs-output-vat","label":"Input vs output VAT"},{"href":"/en/blog/what-is-a-vat-return","label":"What is a VAT return?"},{"href":"/en/blog/how-to-track-business-expenses","label":"How to track business expenses"}],
 "cta_href":"/en/invoice","cta_label":"Create a VAT invoice free",
 "note":"This is general information, not tax advice. Rules, thresholds and time limits differ by country and change over time &mdash; check HMRC guidance (or the ATO or your own tax authority) or speak to an accountant before you claim.",
},
{
 "slug":"what-is-sales-tax-nexus","tag":"Tax",
 "c1":"#b45309","c2":"#f59e0b","oglabel":"Tax",
 "ogline1":"What Is","ogline2":"Sales Tax Nexus?","ogtag":"free invoices, no sign-up",
 "subject":"shipping boxes beside a laptop showing a map, on a small business packing table",
 "title":"What Is Sales Tax Nexus? A Plain-English Guide (US)",
 "ogtitle":"What Is Sales Tax Nexus?",
 "cardh2":"What Is Sales Tax Nexus?",
 "carddesc":"Nexus decides which US states you must collect sales tax for. Learn physical vs economic nexus, what to do once you have it, and how to invoice.",
 "desc":"What sales tax nexus means for US sellers: physical vs economic nexus after South Dakota v. Wayfair, how state thresholds work, marketplace sales, what to do when you trigger nexus, and how to show sales tax on invoices.",
 "lead":"In the US, sales tax is set by states (and often cities and counties), not the federal government. <strong>Nexus</strong> is the connection with a state that obliges you to register, collect its sales tax from customers and file returns there. If you sell across state lines — online, by phone or in person at events — understanding nexus is the first step to getting sales tax right.",
 "sections":[
  {"h2":"Nexus in one sentence","html":"""<p>You have nexus in a state when your business is connected enough to that state that it can require you to collect its sales tax. Without nexus, you generally don't collect that state's tax; with it, you must register and collect on taxable sales delivered there.</p>
<p>There are two main ways to create nexus: <strong>physical presence</strong> and <strong>economic activity</strong>. Each state sets its own rules, so you can have nexus in some states and not others.</p>"""},
  {"h2":"Physical nexus","html":"""<p>Physical nexus is the traditional test. Common triggers include:</p>
<ul>
<li>An office, shop, warehouse or other place of business in the state.</li>
<li>Employees working in the state — and in some states, independent contractors or sales reps.</li>
<li><strong>Inventory stored in the state</strong>, including stock held in a third-party fulfilment warehouse.</li>
<li>Owning or renting property or equipment there.</li>
<li>Regularly attending trade shows or making deliveries in your own vehicles (rules vary).</li>
</ul>
<p>Your home state is almost always a nexus state, because that is where you are based.</p>
<p>Remote work has made this easier to trigger by accident. Hiring a single employee who works from home in another state can, in many states, create physical nexus there, even if you never ship anything to that state. If you take on staff or contractors outside your home state, check what that means for sales tax as well as for payroll.</p>"""},
  {"h2":"Economic nexus after Wayfair","html":"""<p>For years, a seller needed a physical presence before a state could make it collect sales tax. That changed in 2018, when the US Supreme Court decided <strong>South Dakota v. Wayfair</strong>. States may now require remote sellers to collect sales tax once their sales into the state pass a threshold, even with no physical presence.</p>
<p>Since then, every state with a statewide sales tax has introduced an economic nexus rule. The details <strong>vary by state</strong>:</p>
<ul>
<li>Many thresholds are around <strong>$100,000 in sales</strong> into the state in a year; some states use a higher figure.</li>
<li>Some states also count the <strong>number of transactions</strong> (often 200), while many have dropped that test.</li>
<li>States differ on <strong>what counts</strong> — total sales, taxable sales only, or whether marketplace sales are included.</li>
<li>The <strong>measurement period</strong> may be the previous calendar year, the current year or a rolling 12 months.</li>
</ul>
<p>Because these rules change, always confirm the current threshold on each state's revenue department website rather than relying on a list you found once.</p>
<p>Five states — Alaska, Delaware, Montana, New Hampshire and Oregon — have no statewide sales tax, though some Alaska localities levy their own.</p>"""},
  {"h2":"Marketplace sales and services","html":"""<p>If you sell through a large online marketplace, <strong>marketplace facilitator laws</strong> in most states require the marketplace to collect and remit the sales tax on those sales for you. You may still need to track those sales, because some states count them toward your own threshold, and you remain responsible for sales through your own website.</p>
<p>Nexus is only half the question; the other half is <strong>taxability</strong>. Many states don't tax most services, while some tax specific services, digital products or software. A freelancer selling only non-taxable services may have nexus in a state but still have nothing to collect. Check how your specific product or service is treated in each state.</p>"""},
  {"h2":"What to do once you have nexus","html":"""<ol>
<li><strong>Register</strong> for a sales tax permit with the state before you start collecting. Collecting tax without a permit is generally not allowed.</li>
<li><strong>Work out the rate</strong> for each sale. For remote sales most states use the customer's location (destination-based), which can include county, city and special district rates.</li>
<li><strong>Collect the tax</strong> on taxable sales and show it on your invoices and receipts.</li>
<li><strong>Collect exemption or resale certificates</strong> from customers who buy tax-free (for example, wholesalers buying for resale), and keep them on file.</li>
<li><strong>File returns and pay</strong> on the schedule the state assigns — monthly, quarterly or annually — including "zero" returns when you had no sales, if the state requires them.</li>
<li><strong>Review regularly.</strong> Check your sales by state at least quarterly so you spot a new threshold before you cross it.</li>
</ol>
<p>A simple tracking sheet makes step 6 painless. One row per state, updated monthly or quarterly:</p>
<table>
<thead><tr><th>Column</th><th>What to record</th></tr></thead>
<tbody>
<tr><td>State</td><td>Where the customer received the goods or service</td></tr>
<tr><td>Sales this period / year to date</td><td>Using the state's own definition (total or taxable sales)</td></tr>
<tr><td>Transactions year to date</td><td>Only if that state counts transactions</td></tr>
<tr><td>Threshold and measurement period</td><td>Copied from the state's revenue website, with the date you checked</td></tr>
<tr><td>Status</td><td>Below threshold / approaching / registered, plus permit number</td></tr>
</tbody>
</table>
<p>If you realise you had nexus in a past period and didn't collect, many states offer <strong>voluntary disclosure</strong> programmes that can limit penalties. This is a good moment to talk to a sales tax professional.</p>"""},
  {"h2":"How to show sales tax on an invoice","html":"""<p>Show sales tax as a <strong>separate line</strong> below the subtotal, with the rate and jurisdiction, so the customer can see exactly what was charged:</p>
<div class="callout">
<p><strong>Example invoice lines (illustrative rate)</strong></p>
<p>Handmade ceramic planter x 4 — $45.00 each — $180.00</p>
<p>Shipping — $15.00</p>
<p>Subtotal — $195.00</p>
<p>Sales tax (customer's state and local, 7.25%) — $14.14</p>
<p>Total due — $209.14</p>
</div>
<ul>
<li>Whether shipping is taxable differs by state, so check before you include it in the taxable amount.</li>
<li>For a tax-exempt customer, note "Exempt — certificate on file" instead of charging tax.</li>
<li>Keep your permit number and invoice records in case of an audit.</li>
</ul>"""},
  {"h2":"Common mistakes","html":"""<ul>
<li><strong>Assuming no office means no nexus.</strong> Since Wayfair, sales volume alone can create it.</li>
<li><strong>Forgetting inventory in fulfilment centres,</strong> which can create physical nexus in the state where it is stored.</li>
<li><strong>Using one flat rate for every customer</strong> when local rates apply.</li>
<li><strong>Charging tax before registering,</strong> or registering and then never filing.</li>
<li><strong>Not keeping exemption certificates</strong>, which leaves you liable for the tax you didn't collect.</li>
</ul>"""},
 ],
 "faq":[
  {"q":"What is economic nexus?","a":"Economic nexus means a state can require you to collect its sales tax because your sales into that state pass a threshold, even if you have no physical presence there. It became possible after the 2018 South Dakota v. Wayfair Supreme Court decision."},
  {"q":"What is the sales tax nexus threshold?","a":"It varies by state. Many states use around 100,000 dollars in annual sales into the state, some also count a number of transactions such as 200, and some use a higher figure. Always check the current rule on each state's revenue department website."},
  {"q":"Do I need to collect sales tax on marketplace sales?","a":"In most states, marketplace facilitator laws make the marketplace collect and remit sales tax on sales made through it. You are still responsible for sales through your own website and other channels."},
  {"q":"What should I do if I find I had nexus in the past?","a":"Register now, start collecting, and consider the state's voluntary disclosure programme for the past period, which can reduce penalties. A sales tax professional can help you work out what is owed."},
 ],
 "related":[{"href":"/en/blog/sales-tax-on-invoices","label":"Sales tax on invoices"},{"href":"/en/blog/vat-gst-sales-tax-difference","label":"VAT vs GST vs sales tax"},{"href":"/en/invoice","label":"Create an invoice"}],
 "cta_href":"/en/invoice","cta_label":"Create an invoice with sales tax free",
 "note":"This is general information about US sales tax, not tax or legal advice. Nexus thresholds, taxability and filing rules vary by state and change often &mdash; check each state's tax agency or the IRS where relevant, or speak to a sales tax professional.",
},
{
 "slug":"gst-registration-australia","tag":"Tax",
 "c1":"#b45309","c2":"#f59e0b","oglabel":"Tax",
 "ogline1":"How to Register","ogline2":"for GST in Australia","ogtag":"free invoices, no sign-up",
 "subject":"a laptop, coffee cup and paperwork on a sunny desk in a Sydney home office",
 "title":"How to Register for GST in Australia: A Step-by-Step Guide",
 "ogtitle":"How to Register for GST (Australia)",
 "cardh2":"How to Register for GST in Australia",
 "carddesc":"When you must register for GST, the A$75,000 threshold, how to apply with your ABN, and what changes on your invoices once you're registered.",
 "desc":"How to register for GST in Australia: the A$75,000 and A$150,000 thresholds, who must register regardless, getting an ABN first, the ways to apply, voluntary registration, and what to do after you register.",
 "lead":"Goods and Services Tax (GST) is Australia's 10% tax on most goods and services. Not every business has to register — it depends mainly on your <strong>GST turnover</strong>. Once you're registered, you add GST to your prices, issue tax invoices and lodge a Business Activity Statement (BAS). Here is how to tell whether you need to register, and how to do it.",
 "sections":[
  {"h2":"Do you need to register?","html":"""<p>You <strong>must</strong> register for GST when:</p>
<ul>
<li>your business has a <strong>GST turnover of A$75,000 or more</strong> (current or projected), or</li>
<li>you are a <strong>non-profit organisation</strong> with a GST turnover of A$150,000 or more, or</li>
<li>you provide <strong>taxi or ride-sourcing</strong> services (for example, driving for a ride-share platform) — these drivers must register <strong>regardless of turnover</strong>, or</li>
<li>you want to claim fuel tax credits.</li>
</ul>
<p>If none of these apply, registration is optional. Below the threshold you can still choose to register voluntarily (see below).</p>"""},
  {"h2":"How to work out your GST turnover","html":"""<p>GST turnover is your total business income (excluding GST), with a few things left out. The ATO tests it two ways — you must register if <strong>either</strong> reaches the threshold:</p>
<ul>
<li><strong>Current GST turnover:</strong> your income for the current month plus the previous 11 months.</li>
<li><strong>Projected GST turnover:</strong> your expected income for the current month plus the next 11 months.</li>
</ul>
<p>Sales that are <strong>GST-free</strong> (such as most basic food) are included. <strong>Input-taxed</strong> sales (such as residential rent and many financial supplies), sales not connected with your business, and sales not connected with Australia are left out.</p>
<div class="callout">
<p><strong>Example (illustrative figures)</strong></p>
<p>A freelance designer earned A$58,000 over the last 12 months. A new contract will bring in an extra A$2,500 a month from next month, so projected turnover for the next 12 months is about A$85,000.</p>
<p>Projected turnover is over A$75,000, so they must register — even though the last 12 months were under the threshold.</p>
</div>
<p>Once you know you've reached the threshold, you have <strong>21 days</strong> to register.</p>"""},
  {"h2":"Step by step: how to register","html":"""<ol>
<li><strong>Get an ABN first.</strong> You need an Australian Business Number to register for GST. If you don't have one, you can apply for an ABN and GST at the same time through the Business Registration Service on business.gov.au.</li>
<li><strong>Choose how to apply.</strong> If you already have an ABN, register online through the ATO's Online services for business (or Online services for individuals and sole traders), through a registered tax or BAS agent, or by phone.</li>
<li><strong>Pick your GST effective date of registration.</strong> This is the date you start charging GST. If you're registering because you crossed the threshold, it is usually the date you reached it.</li>
<li><strong>Choose your accounting basis.</strong> Cash basis (account for GST when you're paid or pay) is available to smaller businesses; accrual basis (account when invoiced) suits others.</li>
<li><strong>Choose your reporting cycle.</strong> Most small businesses lodge their BAS quarterly; some can report annually, and larger businesses report monthly.</li>
<li><strong>Update your prices and paperwork</strong> from the effective date.</li>
</ol>"""},
  {"h2":"Should you register voluntarily?","html":"""<p>Registering below the threshold can make sense when:</p>
<ul>
<li>your clients are mostly <strong>GST-registered businesses</strong>, who can claim back the GST you charge, so it doesn't make you more expensive to them;</li>
<li>you have significant <strong>start-up costs</strong> with GST in them that you'd like to claim as GST credits;</li>
<li>you expect to pass A$75,000 soon anyway.</li>
</ul>
<p>It may not suit you if most customers are <strong>consumers</strong>, who can't claim GST back, so adding 10% makes you dearer or eats into your margin. It also means lodging a BAS. If you register voluntarily, you generally have to stay registered for at least 12 months.</p>"""},
  {"h2":"What changes on your invoices","html":"""<p>Once registered, charge 10% GST on taxable sales and issue <strong>tax invoices</strong>. For a sale over A$82.50 (including GST), you must give the customer a tax invoice within 28 days if they ask for one. A tax invoice should show:</p>
<ul>
<li>that it is intended to be a tax invoice (the words "Tax invoice" at the top are clearest)</li>
<li>your identity and your <strong>ABN</strong></li>
<li>the date of issue</li>
<li>a brief description of what you sold, including the quantity and price</li>
<li>the GST amount (or a statement that the total price includes GST)</li>
<li>for sales of A$1,000 or more, the buyer's identity or ABN</li>
</ul>
<div class="callout">
<p><strong>Example tax invoice lines</strong></p>
<p>Website design — homepage and 4 inner pages — A$2,400.00</p>
<p>GST (10%) — A$240.00</p>
<p>Total (including GST) — A$2,640.00</p>
</div>
<p><strong>Lodging your BAS.</strong> Each reporting period you report your total sales and the GST on them, and claim the GST credits on your business purchases. On the BAS these appear as G1 (total sales), 1A (GST on sales) and 1B (GST on purchases). If 1A is higher than 1B you pay the difference; if it's lower, you get a refund. Keep tax invoices for purchases so you can support every credit you claim.</p>
<p>If you are <strong>not</strong> registered, don't show GST and don't call your document a tax invoice — just issue a regular invoice with your ABN.</p>"""},
  {"h2":"Common mistakes","html":"""<ul>
<li><strong>Looking only backwards.</strong> A big new contract can push projected turnover over A$75,000 before past income does.</li>
<li><strong>Missing the 21-day window</strong>, which can leave you owing GST on sales you didn't charge it on.</li>
<li><strong>Charging GST before your registration is effective</strong>, or charging it when you're not registered at all.</li>
<li><strong>Forgetting GST-free sales</strong> when calculating turnover — they still count.</li>
<li><strong>Not putting your ABN on invoices</strong>, which can lead business customers to withhold tax from your payment.</li>
</ul>"""},
  {"h2":"Quick checklist","html":"""<ul>
<li>Is my current or projected GST turnover A$75,000 or more (A$150,000 for non-profits)?</li>
<li>Do I provide taxi or ride-sourcing services? If so, register regardless.</li>
<li>Do I have an ABN?</li>
<li>Have I chosen an effective date, accounting basis and BAS cycle?</li>
<li>Have I updated prices, quotes and invoice templates to show GST and the words "Tax invoice"?</li>
</ul>
<p>Our free invoice maker lets you add your ABN, set a 10% GST line and download a tax invoice as a PDF in your browser — no sign-up required.</p>"""},
 ],
 "faq":[
  {"q":"What is the GST registration threshold in Australia?","a":"You must register when your GST turnover is 75,000 Australian dollars or more, or 150,000 for non-profit organisations. Taxi and ride-sourcing drivers must register regardless of turnover."},
  {"q":"Do I need an ABN to register for GST?","a":"Yes. You need an ABN to register for GST. If you don't have one yet, you can apply for both at the same time through the Business Registration Service."},
  {"q":"How long do I have to register once I reach the threshold?","a":"You have 21 days from when you know your GST turnover has reached the threshold to register."},
  {"q":"Can I register for GST if I earn less than 75,000 dollars?","a":"Yes, registration is voluntary below the threshold. If you register voluntarily you generally need to stay registered for at least 12 months, and you must charge GST and lodge a BAS."},
 ],
 "related":[{"href":"/en/blog/australian-tax-invoice-requirements","label":"Australian tax invoice requirements"},{"href":"/en/blog/do-i-need-an-abn-to-invoice","label":"Do I need an ABN to invoice?"},{"href":"/en/invoice","label":"Create an invoice"}],
 "cta_href":"/en/invoice","cta_label":"Create a GST tax invoice free",
 "note":"This is general information, not tax advice. GST rules and thresholds can change &mdash; check the ATO website or ask a registered tax or BAS agent about your situation.",
},

# ---------------- Purchasing ----------------
{
 "slug":"what-is-a-delivery-note","tag":"Purchasing",
 "c1":"#6d28d9","c2":"#a78bfa","oglabel":"Purchasing",
 "ogline1":"What Is a","ogline2":"Delivery Note?","ogtag":"free packing slips, no sign-up",
 "subject":"a delivery driver handing a clipboard and a cardboard box to a shop owner at a doorway",
 "title":"What Is a Delivery Note? (And How It Differs From a Packing Slip)",
 "ogtitle":"What Is a Delivery Note?",
 "cardh2":"What Is a Delivery Note?",
 "carddesc":"A delivery note travels with the goods and is signed on arrival as proof of delivery. Here is what it should include and how it differs from a packing slip.",
 "desc":"What a delivery note is, what to include on one, how it differs from a packing slip, invoice and goods received note, how the signing process works, and common mistakes to avoid.",
 "lead":"A <strong>delivery note</strong> is a document that travels with a shipment and lists what is being delivered. The customer checks the goods against it and <strong>signs a copy</strong>, which the seller keeps as proof of delivery. It usually shows quantities but not prices, and it is one of the simplest ways to prevent \"we never received that\" disputes.",
 "sections":[
  {"h2":"What a delivery note does","html":"""<p>A delivery note has three jobs:</p>
<ul>
<li><strong>It tells the receiver what to expect</strong> — the items, quantities and number of packages in the delivery.</li>
<li><strong>It records what actually arrived</strong>, including anything short, damaged or still to follow.</li>
<li><strong>It proves delivery</strong> once signed, which supports your invoice if a customer later disputes it.</li>
</ul>
<p>You don't need one for every parcel you post to consumers — a packing slip in the box and the carrier's tracking usually do the job. Delivery notes earn their keep when you <strong>deliver to businesses</strong>, deliver <strong>high-value or bulky goods</strong>, use <strong>your own van</strong>, or deliver <strong>in several parts</strong>. In those cases the signed copy is often the only record of exactly what changed hands.</p>
<p>Different places use different names for the same idea: delivery note (common in the UK), delivery docket (Australia and New Zealand), delivery receipt or proof of delivery. Whatever you call it, the principle is the same: a list of goods that is checked and signed at the point of delivery.</p>"""},
  {"h2":"Delivery note vs packing slip vs invoice","html":"""<p>These documents often travel together, which is why they get mixed up:</p>
<table>
<thead><tr><th>Document</th><th>Main purpose</th><th>Prices?</th><th>Signed?</th></tr></thead>
<tbody>
<tr><td>Packing slip</td><td>Lists what is inside a package; used for picking and packing</td><td>Usually not</td><td>Not usually</td></tr>
<tr><td>Delivery note</td><td>Lists what is being handed over; confirms receipt</td><td>Usually not</td><td>Yes, by the receiver</td></tr>
<tr><td>Invoice</td><td>Requests payment</td><td>Yes</td><td>No</td></tr>
<tr><td>Goods received note</td><td>The buyer's internal record of what arrived</td><td>No</td><td>Internal sign-off</td></tr>
</tbody>
</table>
<p>In practice, many small businesses use one document for both packing slip and delivery note, adding a signature box at the bottom. That is perfectly fine as long as someone checks and signs it on delivery.</p>"""},
  {"h2":"What to include","html":"""<ul>
<li><strong>Your business name and contact details</strong></li>
<li><strong>A delivery note number</strong> and the date of dispatch</li>
<li><strong>The customer's name and delivery address</strong>, plus a contact name on site if useful</li>
<li><strong>The customer's purchase order number</strong> and your order or invoice reference, so it can be matched later</li>
<li><strong>Each item:</strong> description, SKU or part number, quantity ordered and quantity delivered</li>
<li><strong>Quantity to follow</strong> for any back-ordered items</li>
<li><strong>Number of packages or pallets</strong> and, if relevant, the carrier and tracking number</li>
<li><strong>A receipt section:</strong> received by (printed name), signature, date and time, and a space for comments such as damage</li>
</ul>
<div class="callout">
<p><strong>Wording you can copy for the receipt box</strong></p>
<p>Received in good condition, subject to the comments below.</p>
<p>Name: ____________ Signature: ____________ Date / time: ____________</p>
<p>Comments (shortages, damage): ________________________</p>
</div>"""},
  {"h2":"Example delivery note lines","html":"""<p>A simple layout that makes part deliveries obvious:</p>
<table>
<thead><tr><th>Item</th><th>SKU</th><th>Ordered</th><th>Delivered</th><th>To follow</th></tr></thead>
<tbody>
<tr><td>Oak shelf bracket, 200 mm</td><td>SB-200</td><td>40</td><td>40</td><td>0</td></tr>
<tr><td>Wall plug pack (100)</td><td>WP-100</td><td>10</td><td>6</td><td>4</td></tr>
<tr><td>Oak shelf board, 900 mm</td><td>OB-900</td><td>20</td><td>20</td><td>0</td></tr>
</tbody>
</table>
<p>Packages: 3 · PO ref: PO-1182 · Delivery note no.: DN-0457</p>"""},
  {"h2":"How the process works","html":"""<ol>
<li><strong>Prepare the note</strong> when the order is packed, from the order or the customer's purchase order.</li>
<li><strong>Print two copies</strong> (or use an electronic proof-of-delivery app): one stays with the customer, one comes back to you.</li>
<li><strong>The receiver checks the goods</strong> against the note — at least the number of packages, and ideally the contents.</li>
<li><strong>They note any problems</strong> (missing boxes, visible damage) before signing.</li>
<li><strong>They sign and date it</strong>, printing their name.</li>
<li><strong>You file the signed copy</strong> with the order and invoice. If the invoice is queried, you can show exactly what was received and by whom.</li>
</ol>
<p><strong>When something is wrong on arrival.</strong> If boxes are missing or damaged, the receiver should write it on the note before signing ("2 of 3 cartons received", "carton 1 crushed — contents not checked"). Then:</p>
<ol>
<li>Photograph any damage on the spot.</li>
<li>Contact the customer the same day to agree whether you'll resend, replace or credit.</li>
<li>Invoice only for what was delivered, or issue a credit note if you've already invoiced in full.</li>
<li>Raise a claim with your carrier promptly — many carriers have short claim windows.</li>
</ol>
<p>Many couriers and delivery apps now capture an <strong>electronic signature and photo</strong> on a phone. That works just as well as paper, as long as you can link the record to your order or delivery note number.</p>
<p>For business customers, the buyer often uses your delivery note to complete their own goods received note and then match it against your invoice and their purchase order (three-way matching). A clear, accurate delivery note helps your invoice get approved and paid faster.</p>"""},
  {"h2":"Common mistakes","html":"""<ul>
<li><strong>No signature or an unreadable one.</strong> Ask for a printed name as well as a signature.</li>
<li><strong>Signing without checking.</strong> Encourage receivers to count packages at least; "signed unchecked" offers less protection.</li>
<li><strong>Missing PO numbers</strong>, which makes matching slow on the customer's side.</li>
<li><strong>Prices on the delivery note</strong> when goods are delivered to a third party, such as a gift or drop-ship. Keep prices on the invoice only.</li>
<li><strong>Not recording part deliveries</strong>, leading to confusion about what is still owed.</li>
</ul>"""},
  {"h2":"Quick checklist","html":"""<ul>
<li>Delivery note number, date and PO reference included</li>
<li>Ordered, delivered and to-follow quantities shown for each line</li>
<li>Number of packages stated</li>
<li>Signature, printed name, date and comments box at the bottom</li>
<li>Signed copy filed with the order and invoice</li>
</ul>
<p>Number delivery notes in their own sequence (for example DN-0001, DN-0002) or reuse the order number with a suffix for part deliveries (ORD-1182-1, ORD-1182-2). Either works; what matters is that any signed note can be traced back to one order and one invoice in seconds.</p>
<p>Our free packing slip tool doubles as a delivery note: add your items and quantities, include the PO number, and download a clean PDF to print — no sign-up needed.</p>"""},
 ],
 "faq":[
  {"q":"Is a delivery note the same as a packing slip?","a":"They are similar and often combined. A packing slip lists what is in a package and is used for packing; a delivery note lists what is being handed over and is signed by the receiver as proof of delivery."},
  {"q":"Should a delivery note show prices?","a":"Usually not. A delivery note is about what was delivered, not what it costs. Prices belong on the invoice, which also keeps them private when goods are delivered to a third party."},
  {"q":"Who signs a delivery note?","a":"The person receiving the goods signs it, ideally with a printed name, date and any comments about shortages or damage. The seller or carrier keeps the signed copy as proof of delivery."},
  {"q":"How long should I keep signed delivery notes?","a":"Keep them with your sales records for the same period as your invoices, since they support the invoice if it is ever disputed. Retention periods depend on your country's rules."},
 ],
 "related":[{"href":"/en/packing-slip","label":"Create a packing slip / delivery note"},{"href":"/en/blog/what-is-a-packing-slip","label":"What is a packing slip?"},{"href":"/en/blog/what-is-a-goods-received-note","label":"What is a goods received note?"}],
 "cta_href":"/en/packing-slip","cta_label":"Create a delivery note free",
},
{
 "slug":"what-is-procurement","tag":"Purchasing",
 "c1":"#6d28d9","c2":"#a78bfa","oglabel":"Purchasing",
 "ogline1":"What Is","ogline2":"Procurement?","ogtag":"free purchase orders, no sign-up",
 "subject":"a small business owner reviewing supplier catalogues and samples at a workshop table",
 "title":"What Is Procurement? A Simple Overview for Small Businesses",
 "ogtitle":"What Is Procurement?",
 "cardh2":"What Is Procurement?",
 "carddesc":"Procurement is everything from spotting a need to paying the supplier. Here is the procure-to-pay cycle in plain English, plus a lightweight setup for small teams.",
 "desc":"What procurement means, how it differs from purchasing, the procure-to-pay cycle step by step, direct vs indirect procurement, and a simple procurement process a small business can set up today.",
 "lead":"<strong>Procurement</strong> is the whole process of getting the goods and services a business needs — from deciding you need something, through choosing a supplier and agreeing terms, to receiving it and paying the invoice. Large organisations have whole procurement teams, but even a two-person business benefits from a simple, repeatable way to buy. Here is how it works.",
 "sections":[
  {"h2":"Procurement vs purchasing","html":"""<p>The two words are often used interchangeably, but there is a useful distinction:</p>
<ul>
<li><strong>Purchasing</strong> is the transaction itself: raising an order and paying for it.</li>
<li><strong>Procurement</strong> is wider. It also covers working out what you need, finding and comparing suppliers, negotiating price and terms, checking what arrives, and managing supplier relationships over time.</li>
</ul>
<p>For a small business, procurement can sound like big-company bureaucracy, but the benefits are practical: fewer duplicate orders, fewer surprise invoices, better prices from suppliers who know you compare, and a clear trail if your accountant or a tax authority asks what a payment was for. Even a sole trader who writes down "what I'm buying, from whom, at what price" before ordering is doing basic procurement.</p>
<p>In other words, purchasing is one stage of procurement. Good procurement is about getting the right thing, at the right quality and total cost, from a reliable supplier — not just the lowest price on the day.</p>"""},
  {"h2":"The procure-to-pay cycle","html":"""<p>Most procurement follows the same sequence, often called <strong>procure-to-pay</strong> (P2P):</p>
<ol>
<li><strong>Identify the need.</strong> Someone needs stock, materials, equipment or a service.</li>
<li><strong>Raise a requisition.</strong> An internal request describing what is needed, why and the rough budget.</li>
<li><strong>Approve it.</strong> A budget holder signs off, usually based on the amount.</li>
<li><strong>Source suppliers.</strong> Use an existing supplier or request quotes (an RFQ) from several.</li>
<li><strong>Select and agree terms.</strong> Compare price, quality, lead time, payment terms and reliability.</li>
<li><strong>Issue a purchase order.</strong> The PO confirms exactly what you're buying, the price and delivery details.</li>
<li><strong>Receive the goods or service.</strong> Check them against the PO and delivery note, and record a goods received note.</li>
<li><strong>Match the invoice.</strong> Compare the supplier's invoice with the PO and the goods received (three-way matching).</li>
<li><strong>Pay</strong> on the agreed terms.</li>
<li><strong>Review the supplier</strong> — were they on time, accurate and easy to work with?</li>
</ol>"""},
  {"h2":"Types of procurement","html":"""<table>
<thead><tr><th>Type</th><th>What it covers</th><th>Example</th></tr></thead>
<tbody>
<tr><td>Direct</td><td>Goods and materials that go into what you sell</td><td>Fabric for a clothing brand, ingredients for a bakery</td></tr>
<tr><td>Indirect</td><td>Things that keep the business running</td><td>Software, office supplies, cleaning, insurance</td></tr>
<tr><td>Goods</td><td>Physical items</td><td>Stock, equipment, packaging</td></tr>
<tr><td>Services</td><td>Work done for you</td><td>Accounting, design, maintenance, freelancers</td></tr>
</tbody>
</table>
<p>Direct procurement usually deserves the most attention, because supplier problems there affect your customers directly. Indirect spend is often where small savings add up unnoticed — duplicate subscriptions are a classic example.</p>"""},
  {"h2":"A lightweight process for small businesses","html":"""<p>You don't need special software to buy well. A simple policy written on one page goes a long way:</p>
<div class="callout">
<p><strong>Sample one-page purchasing policy (adapt the amounts to your business)</strong></p>
<p>Under an amount you set (for example 250): buy directly with the company card; keep the receipt.</p>
<p>Above that amount: get approval from the owner and raise a purchase order before ordering.</p>
<p>Above a higher amount you set (for example 2,500): get at least two written quotes first.</p>
<p>Recurring suppliers: keep a preferred supplier list with agreed prices and payment terms.</p>
<p>All invoices: check against the PO and what was received before paying.</p>
</div>
<p>When you do compare suppliers, a simple scoring grid keeps the decision honest and easy to explain later:</p>
<table>
<thead><tr><th>Criterion</th><th>Supplier A</th><th>Supplier B</th></tr></thead>
<tbody>
<tr><td>Total price, including delivery</td><td>4</td><td>5</td></tr>
<tr><td>Quality or samples</td><td>5</td><td>3</td></tr>
<tr><td>Lead time and reliability</td><td>4</td><td>3</td></tr>
<tr><td>Payment terms</td><td>3</td><td>4</td></tr>
<tr><td>Total (out of 20)</td><td>16</td><td>15</td></tr>
</tbody>
</table>
<p>Scores out of 5 are just an example; weight the criteria that matter most to you.</p>
<p>The exact thresholds are up to you; the point is that everyone knows when a quote, an approval or a PO is needed. Review the policy once a year as the business grows.</p>"""},
  {"h2":"Documents used in procurement","html":"""<ul>
<li><strong>Purchase requisition</strong> — the internal request to buy.</li>
<li><strong>Request for quotation (RFQ)</strong> — asks suppliers to price a defined need.</li>
<li><strong>Quote or estimate</strong> — the supplier's offer.</li>
<li><strong>Purchase order</strong> — your formal order, with a PO number the supplier quotes on its invoice.</li>
<li><strong>Delivery note and goods received note</strong> — confirm what arrived.</li>
<li><strong>Supplier invoice</strong> — the request for payment, matched against the PO.</li>
<li><strong>Contract or framework agreement</strong> — for larger or ongoing relationships.</li>
</ul>
<p>Keeping these linked by the same PO number is what makes the process auditable: anyone can trace a payment back to an approved need.</p>
<div class="callout">
<p><strong>Example of one purchase, linked end to end</strong></p>
<p>Requisition REQ-041: 2 laptops for new staff, approved by owner</p>
<p>Quotes from two suppliers compared; Supplier B chosen</p>
<p>Purchase order PO-1093 sent to Supplier B</p>
<p>Delivery note DN-7781 signed on arrival; goods received note GRN-112 recorded</p>
<p>Supplier invoice INV-5520 quotes PO-1093; matched and approved; paid on 30-day terms</p>
</div>"""},
  {"h2":"Common mistakes","html":"""<ul>
<li><strong>Buying first, raising the PO later.</strong> A retrospective PO adds paperwork without giving you any control.</li>
<li><strong>Choosing on price alone.</strong> Late deliveries, poor quality and short payment terms can cost more than a slightly higher price.</li>
<li><strong>Relying on a single supplier</strong> for something critical with no backup.</li>
<li><strong>Paying invoices without matching them</strong> to what was ordered and received.</li>
<li><strong>No record of agreed prices</strong>, so price creep goes unnoticed.</li>
<li><strong>Auto-renewing subscriptions nobody reviews</strong> — list them, name an owner for each and check them before every renewal date.</li>
</ul>"""},
  {"h2":"Quick checklist","html":"""<ul>
<li>Do we have clear spending thresholds for approvals, quotes and POs?</li>
<li>Do we keep a preferred supplier list with agreed prices and terms?</li>
<li>Does every order above the threshold have a PO number?</li>
<li>Do we check deliveries and match invoices before paying?</li>
<li>Do we review key suppliers at least once a year?</li>
</ul>
<p>When you're ready to raise an order, our free purchase order maker creates a numbered PO as a PDF in your browser — no sign-up needed.</p>"""},
 ],
 "faq":[
  {"q":"What is the difference between procurement and purchasing?","a":"Purchasing is the act of ordering and paying for something. Procurement is the wider process, including identifying needs, sourcing and selecting suppliers, negotiating terms, receiving goods and managing supplier relationships."},
  {"q":"What is procure-to-pay?","a":"Procure-to-pay is the end-to-end cycle from identifying a need and raising a requisition, through issuing a purchase order and receiving the goods, to matching the supplier's invoice and paying it."},
  {"q":"Does a small business need a procurement process?","a":"A simple one, yes. Clear thresholds for when you need approval, quotes or a purchase order help control spending, avoid duplicate orders and make it easier to check invoices before paying."},
 ],
 "related":[{"href":"/en/purchase-order","label":"Create a purchase order"},{"href":"/en/blog/what-is-a-purchase-requisition","label":"What is a purchase requisition?"},{"href":"/en/blog/three-way-matching-explained","label":"Three-way matching explained"}],
 "cta_href":"/en/purchase-order","cta_label":"Create a purchase order free",
},
{
 "slug":"what-is-a-change-order","tag":"Purchasing",
 "c1":"#6d28d9","c2":"#a78bfa","oglabel":"Purchasing",
 "ogline1":"What Is a","ogline2":"Change Order?","ogtag":"free quotes, no sign-up",
 "subject":"a contractor and a homeowner reviewing plans at a kitchen renovation site",
 "title":"What Is a Change Order? How to Write One and Bill It",
 "ogtitle":"What Is a Change Order?",
 "cardh2":"What Is a Change Order?",
 "carddesc":"A change order is a signed amendment to a job's scope, price or timeline. Learn what to include, how to price it and how to bill it on your invoice.",
 "desc":"What a change order is, when you need one, what it should include, how to price a change, the approval process, how to show approved change orders on an invoice, and common mistakes contractors make.",
 "lead":"A <strong>change order</strong> is a written agreement to change the scope, price or schedule of a job after the original contract or quote has been accepted. It is most common in construction and trades, but the same idea works for any project — design, software, events. A signed change order protects both sides: the client knows what extra they're paying for, and you know you'll be paid for it.",
 "sections":[
  {"h2":"When you need a change order","html":"""<p>Use a change order whenever something differs from what was agreed, for example:</p>
<ul>
<li><strong>The client asks for extra work</strong> — another room, an upgraded material, an extra feature.</li>
<li><strong>The client removes work</strong>, which reduces the price (a "deductive" change order).</li>
<li><strong>You find unforeseen conditions</strong> — rotten joists behind a wall, hidden pipework, a site that isn't as described.</li>
<li><strong>Materials or specifications change</strong> because the original item is unavailable.</li>
<li><strong>The timeline changes</strong> because of client delays or the extra work.</li>
</ul>
<p>A typical approval process looks like this:</p>
<ol>
<li>The change is raised — by the client, by you, or by a site discovery.</li>
<li>You describe it and price it on a numbered change order.</li>
<li>The client reviews and signs (or asks questions and you revise it).</li>
<li>You update your schedule, order materials and tell any subcontractors.</li>
<li>The work is done and billed as its own line on the next invoice.</li>
</ol>
<p>The golden rule: <strong>agree the change in writing before doing the work.</strong> A verbal "go ahead" on site is the most common source of payment disputes later.</p>"""},
  {"h2":"What a change order should include","html":"""<ul>
<li><strong>Change order number</strong> (for example CO-01, CO-02) and date</li>
<li><strong>Reference to the original contract or quote</strong> — number, date and project address</li>
<li><strong>Description of the change</strong>: what is being added, removed or substituted, specific enough that nobody can misread it</li>
<li><strong>Reason for the change</strong> (client request, unforeseen condition, design change)</li>
<li><strong>Cost breakdown</strong>: labour, materials, equipment, subcontractors, and any markup</li>
<li><strong>Effect on the schedule</strong>: extra days, or "no change to completion date"</li>
<li><strong>Revised contract total</strong>: original amount, previous approved changes, this change, new total</li>
<li><strong>Payment terms</strong> for the change (with the next progress invoice, or on completion)</li>
<li><strong>Signatures and dates</strong> from both you and the client</li>
</ul>"""},
  {"h2":"Example change order","html":"""<p>A kitchen renovation where the client asks for an extra wall unit and a different worktop (all figures illustrative):</p>
<table>
<thead><tr><th>Item</th><th>Amount</th></tr></thead>
<tbody>
<tr><td>Additional wall unit, supplied and fitted</td><td>$640.00</td></tr>
<tr><td>Worktop upgrade: laminate to solid wood (difference in cost)</td><td>$480.00</td></tr>
<tr><td>Extra labour, 6 hours at $55/hour</td><td>$330.00</td></tr>
<tr><td>Change order total</td><td>$1,450.00</td></tr>
</tbody>
</table>
<div class="callout">
<p><strong>Revised contract summary</strong></p>
<p>Original contract (Quote Q-2210): $12,000.00</p>
<p>Previously approved changes: $0.00</p>
<p>This change order (CO-01): +$1,450.00</p>
<p>Revised contract total: $13,450.00</p>
<p>Schedule impact: completion moves from 14 May to 16 May.</p>
<p>Approved by client: ____________ Date: ________</p>
</div>"""},
  {"h2":"How to price a change","html":"""<ol>
<li><strong>Price it the same way as the original job</strong> — same labour rates and the same approach to materials, so the client sees it is consistent.</li>
<li><strong>Include all the knock-on costs</strong>: extra trips, disposal, rework of finished areas, and any delay to other trades.</li>
<li><strong>Show credits for removed work</strong>, such as the original laminate worktop you no longer need to buy.</li>
<li><strong>State your markup policy</strong> if your contract has one for variations.</li>
<li><strong>Put a validity period on it</strong> if material prices may change before the client signs.</li>
</ol>
<p><strong>Change order or new quote?</strong> If the extra work is linked to the original job and done as part of it, use a change order so everything stays under one contract and one running total. If it's genuinely separate — a different room months later, a new phase the client may or may not go ahead with — a fresh quote is usually cleaner.</p>
<p>If the change can't be priced yet (for example, the extent of hidden damage is unknown), agree a method instead — such as time and materials at your standard rates — and record that on the change order.</p>"""},
  {"h2":"Billing approved change orders","html":"""<p>Once signed, a change order becomes part of the contract. Show it clearly on your invoice so the client can tick it off against what they approved:</p>
<div class="callout">
<p><strong>Example invoice lines</strong></p>
<p>Kitchen renovation per Quote Q-2210 — final 30% stage payment — $3,600.00</p>
<p>Change order CO-01 (extra wall unit, worktop upgrade), approved 2 May — $1,450.00</p>
<p>Total due — $5,050.00</p>
</div>
<ul>
<li>List each change order on <strong>its own line</strong> with its number, so the client can match it.</li>
<li>Never fold approved changes into the main contract figure without explanation.</li>
<li>For progress billing, keep a running summary of original contract, approved changes and amounts invoiced to date.</li>
</ul>"""},
  {"h2":"Common mistakes","html":"""<ul>
<li><strong>Doing the work first and asking for money later.</strong> Without a signature, extra charges are easy to dispute.</li>
<li><strong>Vague descriptions</strong> such as "extra electrics". Spell out exactly what is included.</li>
<li><strong>Forgetting the schedule impact</strong>, then being blamed for finishing late.</li>
<li><strong>Losing track of several small changes</strong> that together add up to a large amount. Number every one, however small.</li>
<li><strong>Not passing changes on to suppliers or subcontractors</strong>, so they work from the old scope.</li>
</ul>
<p>On any job with more than one or two changes, keep a simple <strong>change order log</strong>: number, date raised, short description, amount, days added, status (pending, approved, rejected) and the invoice it was billed on. It takes minutes to maintain and makes the final account easy to agree — the client can see every change, its price and its signature in one place, and nothing approved gets left off the final invoice.</p>"""},
  {"h2":"Quick checklist","html":"""<ul>
<li>Change order numbered and linked to the original quote or contract</li>
<li>Clear description and reason</li>
<li>Cost breakdown and revised contract total</li>
<li>Schedule impact stated</li>
<li>Signed and dated by both sides before the work starts</li>
<li>Listed as its own line on the next invoice</li>
<li>Recorded in the change order log with its status</li>
</ul>
<p>You can price a change as a quick revised quote with our free estimate maker, then bill it on your invoice once the client signs — no sign-up needed.</p>"""},
 ],
 "faq":[
  {"q":"What is a change order in construction?","a":"A change order is a written, signed amendment to a construction contract that changes the scope of work, the price, the schedule, or all three, after the original contract has been agreed."},
  {"q":"Who signs a change order?","a":"Both parties: the contractor who will do the work and the client who is paying for it. On larger projects an architect or project manager may also sign. Get signatures before the extra work starts."},
  {"q":"Can a change order reduce the price?","a":"Yes. If the client removes work or chooses a cheaper option, a deductive change order records the credit and reduces the contract total."},
  {"q":"How do I show a change order on an invoice?","a":"Add it as its own line with the change order number, a short description and the approved amount, separate from the original contract figure, so the client can match it to what they signed."},
 ],
 "related":[{"href":"/en/estimate","label":"Create an estimate"},{"href":"/en/blog/can-i-charge-more-than-i-quoted","label":"Can I charge more than I quoted?"},{"href":"/en/blog/how-to-revise-a-quote","label":"How to revise a quote"}],
 "cta_href":"/en/estimate","cta_label":"Price a change free",
},
{
 "slug":"vendor-vs-supplier-invoice","tag":"Purchasing",
 "c1":"#6d28d9","c2":"#a78bfa","oglabel":"Purchasing",
 "ogline1":"Vendor vs","ogline2":"Supplier Invoice","ogtag":"free purchase orders, no sign-up",
 "subject":"an accounts desk with a tray of incoming paper invoices, a laptop and reading glasses",
 "title":"Vendor Invoice vs Supplier Invoice: The Terms Explained",
 "ogtitle":"Vendor vs Supplier Invoice",
 "cardh2":"Vendor vs Supplier Invoice",
 "carddesc":"Vendor invoice, supplier invoice, purchase invoice, bill — mostly the same thing. Here is what each term means and how to process the invoices you receive.",
 "desc":"Vendor invoice vs supplier invoice explained: what vendors and suppliers are, why both invoice types are the same document in accounts payable, how they differ from sales invoices, and a step-by-step process for checking and paying them.",
 "lead":"If you've seen \"vendor invoice\", \"supplier invoice\", \"purchase invoice\" and \"bill\" used for what looks like the same piece of paper, you're right — in accounting they <strong>usually mean the same thing</strong>: an invoice your business <strong>receives</strong> and has to pay. The words \"vendor\" and \"supplier\" do have slightly different shades of meaning, though, and knowing them helps when you read contracts, software menus and job descriptions.",
 "sections":[
  {"h2":"Vendor vs supplier: the words","html":"""<p>Both are businesses or people you buy from. The difference is mostly about context:</p>
<table>
<thead><tr><th></th><th>Supplier</th><th>Vendor</th></tr></thead>
<tbody>
<tr><td>Typical meaning</td><td>Provides the goods or materials you need, often on an ongoing basis</td><td>Anyone who sells to you — goods or services</td></tr>
<tr><td>Often used for</td><td>Raw materials, stock, components; supply chain relationships</td><td>Software, services, contractors, one-off purchases</td></tr>
<tr><td>Where you'll see it</td><td>Manufacturing, retail, UK and Australian accounting</td><td>US accounting and many software packages</td></tr>
</tbody>
</table>
<p>Usage overlaps heavily. A packaging company could be called your supplier by your warehouse team and a vendor in your accounting software. Neither is wrong.</p>"""},
  {"h2":"The invoice: same document, different names","html":"""<p>From your side as the buyer, these all describe one thing — a request for payment you've received:</p>
<ul>
<li><strong>Vendor invoice</strong> — common in US usage and ERP systems.</li>
<li><strong>Supplier invoice</strong> — common in the UK, Europe and Australia.</li>
<li><strong>Purchase invoice</strong> — the bookkeeping term, as opposed to a sales invoice.</li>
<li><strong>Bill</strong> — the term many accounting apps use for invoices you owe.</li>
</ul>
<p>The document itself is identical to the <strong>sales invoice</strong> the seller issued. It's the same piece of paper; it's just a sales invoice in the seller's books and a vendor or supplier invoice in yours. It goes into <strong>accounts payable</strong> (money you owe), whereas your own sales invoices go into accounts receivable (money owed to you).</p>"""},
  {"h2":"What to check on an incoming invoice","html":"""<p>Before paying any vendor or supplier invoice, check:</p>
<ul>
<li><strong>It's really from that supplier</strong> — name, address, tax number and usual contact details match your records.</li>
<li><strong>It's addressed to your business</strong>, with your correct legal name (important if you want to reclaim VAT or GST).</li>
<li><strong>Your PO number</strong> is quoted, if you issued one.</li>
<li><strong>Items, quantities and prices</strong> match the PO or agreed quote.</li>
<li><strong>You actually received</strong> the goods or service (delivery note or goods received note).</li>
<li><strong>Tax is calculated correctly</strong> and the supplier is registered to charge it.</li>
<li><strong>It isn't a duplicate</strong> of an invoice already paid — check the invoice number and amount.</li>
<li><strong>Bank details haven't changed.</strong> If an invoice or email says they have, confirm by phoning a number you already hold, not one in the email.</li>
</ul>"""},
  {"h2":"Step by step: processing vendor invoices","html":"""<ol>
<li><strong>Receive</strong> the invoice in one place — a dedicated email inbox such as accounts@ works well.</li>
<li><strong>Log it</strong>: supplier, invoice number, date, amount, due date.</li>
<li><strong>Match it</strong> to the purchase order and delivery records (two- or three-way matching).</li>
<li><strong>Resolve differences</strong> with the supplier — ask for a credit note rather than paying a wrong amount.</li>
<li><strong>Approve it</strong> through whoever holds the budget.</li>
<li><strong>Schedule payment</strong> by the due date. Paying neither early nor late helps you manage cash and keep good supplier relationships.</li>
<li><strong>Record the payment</strong> and file the invoice with its PO.</li>
</ol>
<div class="callout">
<p><strong>A simple query email you can adapt</strong></p>
<p>Hi [name], thanks for invoice [number] dated [date]. Our PO [number] was for [quantity] units at [price], but the invoice shows [quantity / price]. Could you send a corrected invoice or a credit note for the difference? We'll process payment as soon as it arrives. Thanks, [your name]</p>
</div>"""},
  {"h2":"If you are the vendor","html":"""<p>When you're the one sending the invoice, everything above tells you how to get paid faster. Your customer's accounts team is going to check your invoice against their PO and delivery records, so make that easy:</p>
<ul>
<li>Quote their <strong>PO number</strong> on every invoice.</li>
<li>Use their <strong>exact legal entity name</strong> and billing address.</li>
<li>Match the <strong>line descriptions and prices</strong> to their PO.</li>
<li>Include your <strong>tax number</strong>, a unique invoice number, payment terms and bank details.</li>
<li>Send it to their <strong>accounts payable address</strong>, not just your day-to-day contact.</li>
</ul>
<p>Many larger customers also ask new vendors to complete a supplier set-up form (with tax and bank details) before they can pay you — ask early so your first invoice isn't held up.</p>"""},
  {"h2":"Vendor invoice vs other purchasing documents","html":"""<p>A vendor invoice is one of several documents in a purchase, and each has a different job:</p>
<table>
<thead><tr><th>Document</th><th>Who issues it</th><th>What it does</th></tr></thead>
<tbody>
<tr><td>Purchase order</td><td>You, the buyer</td><td>Confirms what you want to buy, at what price</td></tr>
<tr><td>Delivery note</td><td>The vendor</td><td>Lists what was delivered; you sign it</td></tr>
<tr><td>Vendor / supplier invoice</td><td>The vendor</td><td>Asks you to pay; creates a payable in your books</td></tr>
<tr><td>Credit note</td><td>The vendor</td><td>Reduces what you owe, e.g. for returns or errors</td></tr>
<tr><td>Statement</td><td>The vendor</td><td>Summarises invoices, credits and payments on your account</td></tr>
<tr><td>Receipt or remittance</td><td>Vendor (receipt) / you (remittance advice)</td><td>Confirms a payment was made or received</td></tr>
</tbody>
</table>
<p>Only the <strong>invoice</strong> (or, for reductions, the credit note) should drive what you pay. A statement is a useful cross-check — if it lists an invoice you've never seen, ask for a copy — but you pay against invoices, not the statement total.</p>
<p>In your books, recording the invoice increases <strong>accounts payable</strong> and records the expense or stock; paying it clears the payable. If you use cash-basis accounting, you may only record it when paid, but keeping a list of unpaid supplier invoices is still essential for cash planning.</p>"""},
 {"h2":"Common mistakes","html":"""<ul>
<li><strong>Paying from the email</strong> without matching the invoice to an order.</li>
<li><strong>Paying a statement</strong> instead of the individual invoices, which can lead to double payments.</li>
<li><strong>Accepting bank detail changes by email</strong> — a common route for invoice fraud.</li>
<li><strong>Losing invoices</strong> in personal inboxes, so they surface only when the supplier chases.</li>
<li><strong>Ignoring credit notes</strong>, so you pay the original invoice in full and the credit sits unused on your account.</li>
</ul>
<p>If you're a sole trader, the same principle applies on a smaller scale: one folder or inbox for bills, a quick check against what you ordered, and payment on the due date.</p>
<p>A short weekly routine — log new invoices, match them, approve them, schedule payments — prevents almost all of these.</p>"""},
 ],
 "faq":[
  {"q":"Is a vendor invoice the same as a supplier invoice?","a":"Yes, in practice they are the same: an invoice your business receives from someone you bought from. Vendor invoice is more common in US usage and software; supplier invoice is more common in the UK, Europe and Australia."},
  {"q":"What is the difference between a vendor and a supplier?","a":"Both sell to you. Supplier usually suggests an ongoing provider of goods or materials, while vendor is broader and can mean anyone you buy goods or services from. The terms overlap heavily."},
  {"q":"Is a vendor invoice the same as a bill?","a":"Yes. Many accounting apps call invoices you receive bills, to distinguish them from the sales invoices you send. They are recorded in accounts payable."},
  {"q":"What should I do if a supplier invoice is wrong?","a":"Don't pay the wrong amount. Contact the supplier, explain the difference against your purchase order or delivery, and ask for a corrected invoice or a credit note."},
 ],
 "related":[{"href":"/en/blog/invoice-vs-bill","label":"Invoice vs bill"},{"href":"/en/blog/purchase-order-vs-invoice","label":"Purchase order vs invoice"},{"href":"/en/purchase-order","label":"Create a purchase order"}],
 "cta_href":"/en/purchase-order","cta_label":"Create a purchase order free",
},

# ---------------- Industries ----------------
{
 "slug":"invoice-for-dog-walkers","tag":"Industries",
 "c1":"#9f1239","c2":"#fb7185","oglabel":"Industries",
 "ogline1":"Invoicing for","ogline2":"Dog Walkers","ogtag":"free invoices, no sign-up",
 "subject":"a dog walker with three happy dogs on leads in a leafy park in autumn",
 "title":"How to Invoice as a Dog Walker (With Example Lines)",
 "ogtitle":"How to Invoice as a Dog Walker",
 "cardh2":"Invoicing for Dog Walkers",
 "carddesc":"Per-walk, weekly or monthly billing, extra-dog charges, cancellations and holidays — how to set up dog walking invoices clients pay on time.",
 "desc":"How to invoice as a dog walker: what to include, per-walk vs weekly and monthly billing, extra dogs and add-ons, cancellation and holiday charges, example invoice lines, and how to get paid on time.",
 "lead":"Dog walking runs on regular, repeat visits, so your invoicing should be just as routine. The aim is an invoice that a busy owner can glance at and pay: <strong>which dog, which days, what rate</strong>, and when it's due. Here's how to set it up, with example lines you can copy.",
 "sections":[
  {"h2":"What to include on a dog walking invoice","html":"""<ul>
<li><strong>Your business name</strong>, contact details and any business or tax number you're required to show</li>
<li><strong>The client's name</strong> and address (the pick-up address, if different)</li>
<li><strong>The dog's name</strong> — owners with more than one dog, or several walkers, appreciate the clarity</li>
<li><strong>A unique invoice number</strong> and the invoice date</li>
<li><strong>The billing period</strong>, for example "Week of 3–7 March" or "March 2026"</li>
<li><strong>Each service</strong> with dates, quantity and rate: walks, drop-ins, extra dogs, add-ons</li>
<li><strong>Any credits</strong> for walks you cancelled, and any late-cancellation charges</li>
<li><strong>Total, due date and how to pay</strong></li>
</ul>"""},
  {"h2":"Per walk, weekly or monthly?","html":"""<p>There are three common ways to bill, and many walkers use more than one:</p>
<ul>
<li><strong>Per walk:</strong> simplest for occasional clients. Invoice after the walk or at the end of the week.</li>
<li><strong>Weekly:</strong> suits regular clients with a fixed schedule. Invoice on Friday for that week, or on Monday in advance.</li>
<li><strong>Monthly in advance:</strong> best for cash flow. The client pays at the start of the month for the walks booked, and you credit or carry over any walks you cancel.</li>
</ul>
<p>For regular clients, billing <strong>in advance</strong> avoids chasing small amounts and makes it clear that a booked slot is reserved for them. Set it up as a recurring invoice so it goes out on the same day every week or month.</p>"""},
  {"h2":"Example invoice lines","html":"""<p>A monthly invoice for a regular client. <strong>The rates below are illustrative only</strong> — set your own based on your area, walk length and experience.</p>
<table>
<thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead>
<tbody>
<tr><td>Solo walk, 60 minutes — Biscuit (Mon, Wed, Fri, March)</td><td>13</td><td>$25.00</td><td>$325.00</td></tr>
<tr><td>Additional dog, same household — Pepper</td><td>13</td><td>$8.00</td><td>$104.00</td></tr>
<tr><td>Weekend drop-in visit, 30 minutes (15 March)</td><td>1</td><td>$20.00</td><td>$20.00</td></tr>
<tr><td>Credit: walk cancelled by walker (21 March)</td><td>1</td><td>−$33.00</td><td>−$33.00</td></tr>
<tr><td>Total due</td><td></td><td></td><td>$416.00</td></tr>
</tbody>
</table>
<div class="callout">
<p><strong>Line wording you can copy</strong></p>
<p>Group walk, 60 min — [dog's name] — [dates]</p>
<p>Solo walk, 30 min — [dog's name] — [dates]</p>
<p>Puppy visit (feed, play, toilet break), 20 min — [dates]</p>
<p>Late cancellation (less than 24 hours' notice) — [date] — charged at full rate per our terms</p>
</div>"""},
  {"h2":"Extras, cancellations and holidays","html":"""<p>Most disputes in dog walking come from things that weren't agreed upfront. Put these in your terms and show them as separate lines when they apply:</p>
<ul>
<li><strong>Additional dogs</strong> from the same household — a per-dog add-on rather than a second full walk.</li>
<li><strong>Add-ons</strong> such as feeding, towel-drying after muddy walks, medication or transport to a further park.</li>
<li><strong>Weekend, evening or public holiday walks</strong> — if you charge more, say so in advance.</li>
<li><strong>Late cancellations</strong> — a common approach is full or partial charge if cancelled with less than 24 hours' notice, because you can't fill the slot.</li>
<li><strong>Your own cancellations</strong> (illness, bad weather) — always credit them clearly, which builds trust.</li>
<li><strong>Key holding</strong> — if you keep keys, note it in your terms rather than on every invoice.</li>
</ul>
<p>The easiest way to avoid awkward conversations is a short set of written terms that every new client receives before the first walk. A sample you can adapt:</p>
<div class="callout">
<p><strong>Sample client terms (adapt to your own policies)</strong></p>
<p>Regular walks are invoiced monthly in advance and payable by the 1st of the month.</p>
<p>Walks cancelled with less than 24 hours' notice are charged in full. Walks we cancel are credited on the next invoice.</p>
<p>Walks on public holidays carry a surcharge of [amount].</p>
<p>Additional dogs from the same household are charged at [amount] per walk.</p>
<p>Invoices unpaid after 14 days may lead to walks being paused until the account is up to date.</p>
</div>"""},
  {"h2":"Getting paid on time","html":"""<ol>
<li><strong>Agree payment terms at the start</strong> — for example "payable in advance by the 1st" or "due within 7 days".</li>
<li><strong>Send invoices on the same day each period</strong> so clients get used to the rhythm.</li>
<li><strong>Offer an easy payment method</strong> — bank transfer details or a payment link on the invoice.</li>
<li><strong>Send a friendly reminder</strong> a day or two after the due date if it hasn't been paid.</li>
<li><strong>Pause new bookings</strong> for clients with overdue balances, as your terms allow.</li>
</ol>
<p>Keep a simple <strong>walk log</strong> — date, dog, start and end time — on your phone or in a notebook. It makes building each invoice quick, and if a client ever queries a charge you can show exactly when each walk happened. It also helps at tax time, together with your invoices and records of business costs such as leads, treats, insurance and travel.</p>"""},
  {"h2":"Common mistakes","html":"""<ul>
<li><strong>Vague lines</strong> like "dog walking — March" with no dates or count. Clients can't check it, so they hold off paying.</li>
<li><strong>Charging cancellation fees nobody agreed to.</strong> Put the policy in writing before the first walk.</li>
<li><strong>Forgetting to credit walks you missed</strong>, which quietly erodes trust.</li>
<li><strong>Billing in arrears for months</strong> before chasing, so small amounts become an awkward big one.</li>
<li><strong>No invoice numbers</strong>, making your records and tax return harder.</li>
<li><strong>Different prices for the same service</strong> with no explanation. If an older client keeps a legacy rate, label it clearly so it doesn't look like an error.</li>
</ul>"""},
  {"h2":"Quick checklist","html":"""<ul>
<li>Dog's name, billing period and walk dates on every invoice</li>
<li>Separate lines for extra dogs, add-ons and holiday rates</li>
<li>Cancellations credited or charged according to written terms</li>
<li>Clear due date and payment method</li>
<li>Recurring schedule set for regular clients</li>
<li>Walk log saved so every line can be checked</li>
</ul>
<p>Our free invoice maker lets you add these lines and download a PDF in seconds without signing up. If you'd rather save regular clients and repeat invoices, that's what the PRO plan is for.</p>"""},
 ],
 "faq":[
  {"q":"Should dog walkers invoice weekly or monthly?","a":"Either works. Weekly suits clients with changing schedules; monthly in advance is easier to manage and better for cash flow for regular clients. Many walkers bill regulars monthly and occasional clients per walk."},
  {"q":"Can I charge for late cancellations?","a":"Yes, if your written terms say so and the client agreed to them before you started. A common approach is to charge for walks cancelled with less than 24 hours' notice, and to show the charge as its own line."},
  {"q":"How do I invoice for more than one dog?","a":"Show the main walk on one line and the extra dog as a separate add-on line with its own rate, naming each dog, so the owner can see exactly what they are paying for."},
 ],
 "related":[{"href":"/en/invoice","label":"Create an invoice"},{"href":"/en/blog/recurring-invoices-explained","label":"Recurring invoices explained"},{"href":"/en/blog/payment-reminder-email","label":"Payment reminder email"}],
 "cta_href":"/en/invoice","cta_label":"Create a dog walking invoice free",
},
{
 "slug":"invoice-for-florists","tag":"Industries",
 "c1":"#9f1239","c2":"#fb7185","oglabel":"Industries",
 "ogline1":"Invoicing for","ogline2":"Florists","ogtag":"free invoices, no sign-up",
 "subject":"a florist arranging a large bouquet of peonies and roses on a wooden workbench",
 "title":"How to Invoice as a Florist: Weddings, Events and Regular Accounts",
 "ogtitle":"How to Invoice as a Florist",
 "cardh2":"Invoicing for Florists",
 "carddesc":"Deposits, itemised arrangements, delivery and set-up, hire items and seasonal substitutions — how florists can invoice weddings, events and regular clients.",
 "desc":"How to invoice as a florist: quoting and invoicing weddings and events, deposits and staged payments, itemising arrangements, delivery, set-up and hire items, substitution clauses, and monthly invoices for corporate accounts.",
 "lead":"Florists juggle very different kinds of work — a one-off bouquet, a wedding booked a year ahead, weekly flowers for a hotel lobby. Each needs a slightly different invoice. The common thread is to <strong>itemise what the client is getting</strong>, take <strong>deposits</strong> for anything booked in advance, and spell out delivery, set-up and hire so there are no surprises. Here's how.",
 "sections":[
  {"h2":"What to include on a florist's invoice","html":"""<ul>
<li><strong>Your business details</strong> and any tax or business number you need to show</li>
<li><strong>The client's name</strong> and billing address, plus the <strong>event date and venue</strong> where relevant</li>
<li><strong>Invoice number and date</strong>, and the quote or order it relates to</li>
<li><strong>Each arrangement as its own line</strong> with quantity and price</li>
<li><strong>Delivery, set-up and collection</strong> as separate lines</li>
<li><strong>Hire items</strong> (vases, stands, arches) and any refundable damage deposit</li>
<li><strong>Deposits already paid</strong>, deducted from the balance</li>
<li><strong>Total, due date and payment details</strong></li>
</ul>
<p>For everyday walk-in and online orders, customers normally pay at the time of ordering, so a <strong>receipt</strong> is usually what they need rather than an invoice. Invoices come into their own for weddings, events, corporate accounts and trade customers such as funeral directors, venues and planners who order on account. For delivered gifts, keep the price off anything that goes with the flowers — the card and delivery paperwork should show the message and recipient, not the cost.</p>"""},
  {"h2":"Weddings and events: deposits and staged payments","html":"""<p>Event work is booked months ahead and involves ordering perishable stock, so protect yourself with a clear payment schedule in your quote or contract. A common structure looks like this (adjust the percentages to your own terms):</p>
<ol>
<li><strong>Booking deposit</strong> to secure the date — often stated as non-refundable because you turn away other bookings.</li>
<li><strong>Final details and balance</strong> confirmed a few weeks before the event, once numbers and designs are fixed.</li>
<li><strong>Balance due before the event</strong>, typically before you place your flower order with growers or wholesalers.</li>
</ol>
<p>Invoice each stage separately, and always show what has already been paid so the client sees a running total.</p>
<div class="callout">
<p><strong>Wording you can copy for a deposit invoice</strong></p>
<p>Booking deposit for wedding flowers — [couple's names] — [date] at [venue]. Secures your date. Deducted from your final balance. Non-refundable per our terms and conditions.</p>
</div>"""},
  {"h2":"Example wedding invoice lines","html":"""<p><strong>All prices below are illustrative</strong> — your pricing will depend on flowers, season, design and location.</p>
<table>
<thead><tr><th>Description</th><th>Qty</th><th>Price</th><th>Amount</th></tr></thead>
<tbody>
<tr><td>Bridal bouquet, garden style (peony, rose, eucalyptus)</td><td>1</td><td>$220.00</td><td>$220.00</td></tr>
<tr><td>Bridesmaid bouquets</td><td>3</td><td>$85.00</td><td>$255.00</td></tr>
<tr><td>Buttonholes</td><td>6</td><td>$15.00</td><td>$90.00</td></tr>
<tr><td>Table centrepieces, low</td><td>10</td><td>$60.00</td><td>$600.00</td></tr>
<tr><td>Arch hire with floral installation</td><td>1</td><td>$450.00</td><td>$450.00</td></tr>
<tr><td>Delivery, set-up and evening collection</td><td>1</td><td>$120.00</td><td>$120.00</td></tr>
<tr><td>Less booking deposit paid (12 January)</td><td></td><td></td><td>−$400.00</td></tr>
<tr><td>Balance due by 1 June</td><td></td><td></td><td>$1,335.00</td></tr>
</tbody>
</table>"""},
  {"h2":"Delivery, set-up and hire items","html":"""<ul>
<li><strong>Delivery:</strong> charge by distance zone or a flat fee, and note any timed or out-of-hours delivery charge.</li>
<li><strong>Set-up and breakdown:</strong> large installations take hours on site — show this labour rather than hiding it in arrangement prices.</li>
<li><strong>Collection:</strong> if you return to collect hire items after an event, include it, especially for late-night collections.</li>
<li><strong>Hire items:</strong> list vases, stands and arches as hire, not sale. If you take a refundable damage deposit, show it separately and state when it will be returned.</li>
</ul>"""},
  {"h2":"Seasonal substitutions and price changes","html":"""<p>Flowers are natural products: availability and wholesale prices change with season and weather. Protect yourself in your quote and repeat it on the invoice terms:</p>
<div class="callout">
<p><strong>Substitution clause you can adapt</strong></p>
<p>Flowers are seasonal and availability can change. If a specified flower is unavailable or below standard, we will substitute a flower of similar style, colour and value, keeping the overall design as agreed.</p>
</div>
<p><strong>Cancellations and postponements.</strong> Decide in advance what happens if an event is cancelled or moved: whether the deposit is kept, whether it can transfer to a new date, and what is payable if you've already ordered flowers or built pieces. If you do cancel or move a booking, issue a short invoice or credit note that shows exactly what was charged and what was refunded, so both sides have a clear record.</p>
<p>Also set a <strong>validity period on quotes</strong> for events far in the future, or state that the price is fixed once the deposit is paid — whichever you can stand behind.</p>"""},
  {"h2":"Corporate and regular accounts","html":"""<p>Hotels, restaurants, offices and shops that take weekly flowers are best billed <strong>monthly</strong>:</p>
<ul>
<li>One line per delivery (or per week) with the date and what was delivered or replaced.</li>
<li>The client's <strong>PO number</strong>, if they use one — larger businesses often won't pay without it.</li>
<li>Clear payment terms, such as 14 or 30 days.</li>
<li>Extras, like seasonal displays, as separate lines with their own approval.</li>
</ul>
<p>A recurring monthly invoice saves time and keeps your cash flow steady.</p>
<div class="callout">
<p><strong>Example monthly account lines</strong></p>
<p>Reception arrangement, weekly refresh — 2, 9, 16, 23 and 30 September — 5 x [weekly price]</p>
<p>Restaurant table posies, weekly — 5 x [price]</p>
<p>Seasonal window display (approved 28 August) — [price]</p>
<p>PO reference: [client's PO number] · Payment due within 30 days</p>
</div>
<p>Agree in writing what a "weekly arrangement" includes — size, style and whether vases and water changes are part of the service — so you're not expected to deliver more when flower prices rise in peak seasons. If you need to raise prices, give regular clients notice before the new rate appears on an invoice.</p>"""},
  {"h2":"Common mistakes and a checklist","html":"""<p>Mistakes that cost florists money:</p>
<ul>
<li>Ordering stock for an event before the balance is paid.</li>
<li>Bundling delivery and set-up into arrangement prices, then having no way to charge for a difficult venue.</li>
<li>No substitution clause, leading to disputes over a changed flower.</li>
<li>Not recording hire items, so they aren't returned or charged for.</li>
</ul>
<p>Before you send each invoice, check:</p>
<ul>
<li>Event date and venue (or delivery dates) included</li>
<li>Each arrangement itemised</li>
<li>Delivery, set-up, collection and hire on their own lines</li>
<li>Deposits deducted and balance due date clear</li>
<li>Substitution and cancellation terms referenced</li>
<li>Hire items listed with their return date and any damage deposit</li>
</ul>"""},
 ],
 "faq":[
  {"q":"How much deposit should a florist take for a wedding?","a":"It is up to you and your terms. Many florists take a booking deposit to secure the date and ask for the balance a few weeks before the event, before ordering flowers. State the amount and whether it is refundable in your quote."},
  {"q":"Should delivery and set-up be separate lines?","a":"Yes. Showing delivery, set-up and collection separately makes your arrangement prices clearer and lets you adjust for distance, timing and difficult venues."},
  {"q":"How should florists invoice regular business clients?","a":"Usually with a monthly invoice listing each delivery by date, quoting the client's purchase order number if they use one, with clear payment terms such as 14 or 30 days."},
 ],
 "related":[{"href":"/en/estimate","label":"Create a quote"},{"href":"/en/blog/how-to-ask-for-a-deposit","label":"How to ask for a deposit"},{"href":"/en/blog/invoice-for-event-planners","label":"Invoicing for event planners"}],
 "cta_href":"/en/invoice","cta_label":"Create a florist invoice free",
},
{
 "slug":"invoice-for-carpenters","tag":"Industries",
 "c1":"#9f1239","c2":"#fb7185","oglabel":"Industries",
 "ogline1":"Invoicing for","ogline2":"Carpenters","ogtag":"free invoices, no sign-up",
 "subject":"a carpenter's workbench with timber offcuts, a tape measure and hand tools in warm workshop light",
 "title":"How to Invoice as a Carpenter or Joiner",
 "ogtitle":"How to Invoice as a Carpenter",
 "cardh2":"Invoicing for Carpenters",
 "carddesc":"Labour, timber and fixings, deposits for materials, stage payments and variations — how carpenters and joiners can invoice clearly and get paid.",
 "desc":"How to invoice as a carpenter or joiner: splitting labour and materials, day rate vs fixed price, deposits for timber, stage payments on bigger builds, variations and extras, example invoice lines and common mistakes.",
 "lead":"Carpentry jobs range from hanging a door to building a fitted kitchen, and the way you invoice should scale with the job. The essentials don't change: <strong>split labour from materials</strong>, tie the invoice to the quote, and <strong>get money for timber before you buy it</strong> on bigger jobs. Here's a practical setup with example lines.",
 "sections":[
  {"h2":"What to include on a carpentry invoice","html":"""<ul>
<li><strong>Your business details</strong> and any tax or registration numbers you're required to show</li>
<li><strong>The client's name</strong> and the <strong>job address</strong></li>
<li><strong>Invoice number, date</strong> and the quote reference</li>
<li><strong>A description of the work</strong>, specific enough to identify it: "Supply and fit 3 oak floating shelves, living room alcove"</li>
<li><strong>Labour</strong> — hours or days, or the agreed fixed price</li>
<li><strong>Materials</strong> — timber, sheet materials, fixings, finishes and hardware</li>
<li><strong>Other costs</strong> — waste removal, tool or equipment hire, parking</li>
<li><strong>Deposits or stage payments already received</strong></li>
<li><strong>Tax</strong> if you're registered, then the total, due date and payment details</li>
</ul>"""},
  {"h2":"Day rate or fixed price?","html":"""<ul>
<li><strong>Fixed price</strong> works for well-defined jobs: fitting a set number of doors, building a specified wardrobe. The client gets certainty and you're rewarded for working efficiently. Itemise the main elements so the client sees what's included.</li>
<li><strong>Day rate or hourly rate plus materials</strong> works when the extent of the work is unclear — repairs, older properties, jobs where you can't see what's behind a wall until you open it.</li>
</ul>
<p>Whichever you choose, write it on the quote and mirror it on the invoice. If you work on a day rate, keep a simple timesheet so you can list dates and hours.</p>
<p>A good invoice starts with a good quote. Before the job, write down:</p>
<ul>
<li><strong>Exactly what is included</strong> — for example, "supply, build and fit; primed ready for decorating" versus "including two coats of paint".</li>
<li><strong>What is excluded</strong> — making good plaster, decorating, electrical work, moving furniture.</li>
<li><strong>Who supplies what</strong> — if the client is buying the doors or worktops themselves, say so.</li>
<li><strong>How extras will be charged</strong> — your day or hourly rate plus materials.</li>
</ul>
<p>When the invoice uses the same wording as the quote, the client can tick it off line by line, and there's far less room for "I thought that was included".</p>"""},
  {"h2":"Example invoice lines","html":"""<p>A fitted alcove unit priced as labour plus materials. <strong>All rates and prices are illustrative</strong> — use your own.</p>
<table>
<thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead>
<tbody>
<tr><td>Labour: build and fit alcove cupboards and shelves (12–14 May)</td><td>3 days</td><td>$280.00</td><td>$840.00</td></tr>
<tr><td>Materials: MDF and pine sheet and timber (receipts available)</td><td>1</td><td>$365.00</td><td>$365.00</td></tr>
<tr><td>Hardware: hinges, handles, shelf pins</td><td>1</td><td>$78.00</td><td>$78.00</td></tr>
<tr><td>Waste removal</td><td>1</td><td>$40.00</td><td>$40.00</td></tr>
<tr><td>Less materials deposit paid 5 May</td><td></td><td></td><td>−$400.00</td></tr>
<tr><td>Balance due</td><td></td><td></td><td>$923.00</td></tr>
</tbody>
</table>
<div class="callout">
<p><strong>Description wording you can copy</strong></p>
<p>Supply and hang 4 internal doors, including hinges, latches and handles — ground floor</p>
<p>Labour: repair and refit sash window, front bedroom — 5 hours</p>
<p>Materials: treated softwood decking boards, joists and fixings, per quote Q-0312</p>
</div>"""},
  {"h2":"Deposits and stage payments","html":"""<p>Timber, sheet materials and hardware can be a big upfront cost. For anything beyond a small job, ask for a <strong>materials deposit</strong> before you order, and show it as a deduction on the final invoice.</p>
<p>For larger builds — kitchens, staircases, garden rooms — agree <strong>stage payments</strong> linked to clear milestones, for example:</p>
<ol>
<li>Deposit on acceptance, to cover materials</li>
<li>A stage payment when the carcasses or frame are complete</li>
<li>The balance on completion and sign-off</li>
</ol>
<p>Invoice each stage as it's reached, quoting the stage name and showing the running total paid against the contract price.</p>"""},
  {"h2":"Variations, extras and subcontracting","html":"""<ul>
<li><strong>Extras:</strong> if the client asks for more (another shelf, a different finish), agree the price in writing before doing it and bill it as a separate line — never as a surprise in the final total.</li>
<li><strong>Unforeseen work:</strong> if you find rot or uneven walls that change the job, stop, explain, and agree how it will be charged.</li>
<li><strong>Materials markup:</strong> some carpenters charge materials at cost and others add a handling margin. Either is fine — just be consistent and upfront about it.</li>
<li><strong>Working for a main contractor:</strong> follow their invoicing requirements and quote their job or PO reference. In the UK, subcontractors in construction may also fall under the Construction Industry Scheme, which affects how payments are made.</li>
</ul>"""},
  {"h2":"Common mistakes","html":"""<ul>
<li><strong>One-line invoices</strong> such as "Carpentry work — $2,000" that give the client nothing to check.</li>
<li><strong>Buying materials with your own money</strong> on big jobs with no deposit.</li>
<li><strong>Verbal extras</strong> that the client later says they didn't agree to.</li>
<li><strong>Losing material receipts</strong>, making it hard to justify costs or claim them as business expenses.</li>
<li><strong>Waiting weeks to invoice</strong> after finishing, when the job is no longer fresh in the client's mind.</li>
</ul>
<p>Keep every timber merchant and hardware receipt with the job reference written on it, or photograph it straight away. Those receipts back up your materials lines if the client asks, and they're your evidence for business expenses (and any VAT or GST you can reclaim, if you're registered). Leftover materials you charged the client for belong to the client — offer them, or credit them if you take them back for another job.</p>"""},
  {"h2":"Quick checklist","html":"""<ul>
<li>Job address and quote reference on the invoice</li>
<li>Labour and materials shown separately</li>
<li>Deposits and stage payments deducted</li>
<li>Extras listed as their own approved lines</li>
<li>Tax shown correctly if registered</li>
<li>Invoice sent on the day you finish, with clear payment terms</li>
<li>Material receipts filed with the job reference</li>
</ul>
<p>Send the invoice on the day you finish — while the client is still admiring the work — and make paying easy with bank details or a payment link on the invoice. If payment is late, a polite reminder that quotes the invoice number and due date usually does the trick.</p>
<p>Our free invoice maker lets you itemise labour and materials, deduct deposits and download a PDF from your phone on site — no sign-up needed.</p>"""},
 ],
 "faq":[
  {"q":"Should carpenters show labour and materials separately?","a":"Yes. Separate lines for labour, materials and other costs make the invoice easier to check, show the value of your time, and help if materials need to be queried or claimed as expenses."},
  {"q":"Should I take a deposit for carpentry work?","a":"For anything beyond a small job, a materials deposit before you order timber and hardware is common. On larger builds, agree stage payments linked to milestones, with the balance on completion."},
  {"q":"How do I charge for extra work the client asks for?","a":"Agree the price in writing before doing the extra work, then bill it as a separate line on the invoice with a short description, so the client can see it is the change they approved."},
 ],
 "related":[{"href":"/en/invoice","label":"Create an invoice"},{"href":"/en/blog/invoice-for-contractors","label":"Invoicing for contractors"},{"href":"/en/blog/what-is-the-construction-industry-scheme","label":"What is the Construction Industry Scheme?"}],
 "cta_href":"/en/invoice","cta_label":"Create a carpentry invoice free",
},
{
 "slug":"invoice-for-videographers","tag":"Industries",
 "c1":"#9f1239","c2":"#fb7185","oglabel":"Industries",
 "ogline1":"Invoicing for","ogline2":"Videographers","ogtag":"free invoices, no sign-up",
 "subject":"a cinema camera on a tripod with an editing laptop in a softly lit studio",
 "title":"How to Invoice as a Videographer",
 "ogtitle":"How to Invoice as a Videographer",
 "cardh2":"Invoicing for Videographers",
 "carddesc":"Shoot days, editing, crew, kit, revisions, licensing and deposits — how videographers can itemise invoices and get paid before final delivery.",
 "desc":"How to invoice as a videographer: itemising pre-production, shoot days, crew, equipment and editing, revision rounds, music licensing and usage rights, deposits and milestone payments, and releasing final files on payment.",
 "lead":"A video project has many moving parts — planning, shoot days, crew, kit, editing, revisions, music — and a single \"video production\" line hides all of them. Clients pay faster when they can see what they're paying for, and you're protected when the scope grows. Here's how to structure a videographer's invoice, with example lines.",
 "sections":[
  {"h2":"What to include","html":"""<ul>
<li><strong>Your business details</strong> and any tax number you're required to show</li>
<li><strong>The client's name</strong>, company and PO number if they use one</li>
<li><strong>Project name</strong>, shoot date(s) and the quote reference</li>
<li><strong>Itemised services:</strong> pre-production, filming, crew, equipment, editing, extras</li>
<li><strong>Deliverables:</strong> what you'll hand over (for example "1 × 90-second brand film, 3 × 15-second social cut-downs, 1080p and 4K")</li>
<li><strong>Usage rights or licence</strong> granted, if relevant</li>
<li><strong>Expenses:</strong> travel, accommodation, location fees, music licences</li>
<li><strong>Deposits already paid</strong>, the balance, due date and payment details</li>
</ul>"""},
  {"h2":"How videographers typically price","html":"""<ul>
<li><strong>Half-day and full-day shoot rates</strong> for filming time, often with an overtime rate beyond a set number of hours.</li>
<li><strong>Editing</strong> by the day or hour, or included in a package for a defined output.</li>
<li><strong>Packages</strong> for repeat formats — weddings, event highlight films, interview series.</li>
<li><strong>Project fees</strong> for bigger productions, broken down on the quote and invoiced by milestone.</li>
</ul>
<p>For packaged work such as weddings, keep the package as one main line but list what it contains underneath, so the couple can see the value:</p>
<div class="callout">
<p><strong>Example package line (illustrative)</strong></p>
<p>Wedding film package "Full Day" — [date], [venue] — $[price]</p>
<p>Includes: coverage from preparations to first dance (up to 10 hours), two videographers, 4–6 minute highlight film, full ceremony and speeches edit, online delivery gallery.</p>
<p>Add-ons: drone footage (subject to venue permission and conditions) — $[price]; next-day teaser edit — $[price]</p>
</div>
<p>Whatever your model, separate <strong>your time</strong> from <strong>pass-through costs</strong> (hired kit, crew, licences, travel). It makes the invoice easier to approve and stops you absorbing costs you meant to pass on.</p>"""},
  {"h2":"Example invoice lines","html":"""<p>A small corporate brand film. <strong>All figures are illustrative</strong> — set your own rates.</p>
<table>
<thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead>
<tbody>
<tr><td>Pre-production: script outline, shot list, location recce</td><td>1 day</td><td>$500.00</td><td>$500.00</td></tr>
<tr><td>Filming, full day (up to 10 hours) — 18 April</td><td>1 day</td><td>$1,200.00</td><td>$1,200.00</td></tr>
<tr><td>Camera assistant / sound recordist</td><td>1 day</td><td>$400.00</td><td>$400.00</td></tr>
<tr><td>Lighting kit hire</td><td>1 day</td><td>$150.00</td><td>$150.00</td></tr>
<tr><td>Editing and colour grade, incl. 2 revision rounds</td><td>3 days</td><td>$500.00</td><td>$1,500.00</td></tr>
<tr><td>Music licence (stock track, standard online use)</td><td>1</td><td>$60.00</td><td>$60.00</td></tr>
<tr><td>Less 50% deposit paid 2 April</td><td></td><td></td><td>−$1,905.00</td></tr>
<tr><td>Balance due before final file delivery</td><td></td><td></td><td>$1,905.00</td></tr>
</tbody>
</table>"""},
  {"h2":"Revisions, rights and raw footage","html":"""<p>These three cause most disputes, so define them in your quote and reference them on the invoice:</p>
<ul>
<li><strong>Revision rounds:</strong> state how many are included (for example two), and the rate for extra rounds. Bill additional rounds as their own line.</li>
<li><strong>Usage rights:</strong> say what the client may use the video for — website and social, paid ads, broadcast — and for how long, if limited. Broader use can carry a higher fee.</li>
<li><strong>Raw footage:</strong> clients often assume they'll get everything that was shot. If you supply raw files, consider charging for the time and storage, and say so upfront.</li>
<li><strong>Music:</strong> licences are usually tied to specific uses. Note the licence type on the invoice so the client doesn't use the track somewhere it isn't covered.</li>
</ul>
<div class="callout">
<p><strong>Terms wording you can adapt</strong></p>
<p>Includes two rounds of revisions on the edit. Further revisions are charged at [rate] per hour. Final files are delivered on receipt of full payment. Licence: online and social media use by [client], no time limit. Paid advertising and broadcast use by separate agreement.</p>
</div>"""},
  {"h2":"Deposits and getting paid before delivery","html":"""<ol>
<li><strong>Take a deposit to book the date</strong> — shoot days can't be resold at short notice. Many videographers ask for a percentage upfront; choose what suits your clients.</li>
<li><strong>Invoice milestones on longer projects</strong>: for example on booking, after the shoot, and on final approval.</li>
<li><strong>Share watermarked or low-resolution previews</strong> for review, and release the final high-resolution files once the balance is paid.</li>
<li><strong>Quote the client's PO number</strong> on corporate invoices and send them to the accounts address, not just your marketing contact.</li>
</ol>
<p><strong>Cancellations and postponements.</strong> State in your terms what happens to the deposit if the client cancels or moves the shoot — for example, kept if cancelled within a set period, or transferable once to a new date. If the client cancels after the shoot but before the edit, invoice for the work done so far. Clear terms make these invoices easy to send and hard to argue with.</p>
<p><strong>Travel and expenses.</strong> For shoots away from your base, agree upfront whether travel is included or charged on top — mileage, train or flight fares, accommodation, parking and meals on long days. Show these as separate expense lines on the invoice, with receipts available on request. For overnight shoots, it's reasonable to ask for travel costs in the deposit so you aren't funding the client's project from your own pocket.</p>"""},
  {"h2":"Common mistakes","html":"""<ul>
<li><strong>Unlimited revisions</strong> by default, turning a three-day edit into ten.</li>
<li><strong>Handing over final files before payment</strong>, leaving you with nothing to hold.</li>
<li><strong>Forgetting pass-through costs</strong> like kit hire, crew and parking.</li>
<li><strong>Vague deliverables</strong>, so the client expects more versions or formats than you priced — spell out length, aspect ratios (for example 16:9 and 9:16) and resolution.</li>
<li><strong>No usage terms</strong>, leading to arguments when a "social video" turns up in a TV ad.</li>
</ul>"""},
  {"h2":"Quick checklist","html":"""<ul>
<li>Project name, shoot dates and quote reference included</li>
<li>Time, crew, kit and editing on separate lines</li>
<li>Deliverables and revision rounds stated</li>
<li>Usage rights and music licence noted</li>
<li>Deposit deducted; balance due before final delivery</li>
<li>Travel and other expenses shown as separate lines</li>
<li>Cancellation and postponement terms referenced</li>
</ul>
<p>Our free invoice maker lets you itemise every part of a production and download a polished PDF — no sign-up needed.</p>"""},
 ],
 "faq":[
  {"q":"Should videographers take a deposit?","a":"Yes, it is common. A deposit secures the shoot date, which is hard to rebook at short notice. The balance is usually invoiced after the shoot or on final approval, before the final files are released."},
  {"q":"How do I charge for extra revisions?","a":"State how many revision rounds are included in your quote, then bill any extra rounds as a separate line at your agreed hourly or per-round rate."},
  {"q":"Should usage rights be on the invoice?","a":"It helps. A short line or note stating what the client may use the video for, and any limits, avoids disputes later and supports charging more for broader use such as paid ads or broadcast."},
 ],
 "related":[{"href":"/en/invoice","label":"Create an invoice"},{"href":"/en/blog/invoice-for-photographers","label":"Invoicing for photographers"},{"href":"/en/blog/milestone-billing-explained","label":"Milestone billing explained"}],
 "cta_href":"/en/invoice","cta_label":"Create a videography invoice free",
},
{
 "slug":"invoice-for-copywriters","tag":"Industries",
 "c1":"#9f1239","c2":"#fb7185","oglabel":"Industries",
 "ogline1":"Invoicing for","ogline2":"Copywriters","ogtag":"free invoices, no sign-up",
 "subject":"a copywriter's desk with a laptop, an open notebook of handwritten headlines and a coffee",
 "title":"How to Invoice as a Copywriter",
 "ogtitle":"How to Invoice as a Copywriter",
 "cardh2":"Invoicing for Copywriters",
 "carddesc":"Per project, per word, hourly or retainer — how copywriters can itemise deliverables, handle revisions, kill fees and rights, and get paid on time.",
 "desc":"How to invoice as a copywriter: choosing project, per-word, hourly or retainer pricing, itemising deliverables, revision rounds, rush and kill fees, transfer of rights on payment, example invoice lines and a checklist.",
 "lead":"Copywriting invoices go wrong when the client can't connect the number to the words they received. The fix is to <strong>name the deliverables</strong>, state <strong>what's included</strong> (research, revisions, rights), and show any extras as separate lines. Here's how to set up invoices that get approved quickly, with lines you can copy.",
 "sections":[
  {"h2":"What to include","html":"""<ul>
<li><strong>Your name or business name</strong>, contact details and any tax number you're required to show</li>
<li><strong>The client's company name</strong>, billing contact and <strong>PO number</strong> if they use one</li>
<li><strong>Invoice number and date</strong>, and the project or brief it relates to</li>
<li><strong>Each deliverable</strong> on its own line: "Homepage copy (approx. 800 words)", "5 product descriptions"</li>
<li><strong>Pricing basis</strong> — project fee, per word, hourly or retainer</li>
<li><strong>Revision rounds included</strong> and any extra rounds charged</li>
<li><strong>Extras</strong>: rush fee, additional research, interviews</li>
<li><strong>Total, due date and payment details</strong></li>
</ul>"""},
  {"h2":"Choosing how to price","html":"""<table>
<thead><tr><th>Model</th><th>Best for</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Project fee</td><td>Defined deliverables: a landing page, an email sequence</td><td>Scope creep — define deliverables and revisions</td></tr>
<tr><td>Per word</td><td>Articles and blog content</td><td>Short, high-value copy (taglines, ads) is undervalued by word count</td></tr>
<tr><td>Hourly or day rate</td><td>Editing, workshops, unclear briefs</td><td>Clients may question hours — keep a time log</td></tr>
<tr><td>Monthly retainer</td><td>Ongoing content or on-call copy support</td><td>Define what's included each month and what happens to unused time</td></tr>
</tbody>
</table>
<p>Whatever you choose, quote in the same terms you'll invoice in. If you quoted "approx. 1,500 words at a per-word rate", invoice the agreed word count rather than the final count, unless you agreed to bill on actual length — and say which on the quote.</p>
<p>Many copywriters use project fees for strategic work and per-word or retainer pricing for regular content. Use whichever fits the job, and say which one applies on the invoice.</p>"""},
  {"h2":"Example invoice lines","html":"""<p>A website copy project with an extra. <strong>Figures are illustrative</strong> — set your own fees.</p>
<table>
<thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead>
<tbody>
<tr><td>Website copy: homepage, About and Services (3 pages) incl. 2 revision rounds</td><td>1</td><td>$1,800.00</td><td>$1,800.00</td></tr>
<tr><td>SEO meta titles and descriptions, 3 pages</td><td>3</td><td>$40.00</td><td>$120.00</td></tr>
<tr><td>Additional revision round (Services page), requested 9 June</td><td>2 hrs</td><td>$75.00</td><td>$150.00</td></tr>
<tr><td>Less 50% deposit paid 20 May</td><td></td><td></td><td>−$900.00</td></tr>
<tr><td>Balance due</td><td></td><td></td><td>$1,170.00</td></tr>
</tbody>
</table>
<div class="callout">
<p><strong>Line wording you can copy</strong></p>
<p>Blog article: "[title]" — approx. 1,500 words, incl. research and 1 revision round</p>
<p>Email sequence: 5 welcome emails with subject lines</p>
<p>Monthly content retainer — [month]: 4 articles and 8 social captions as per agreement</p>
<p>Rush fee: delivery within 48 hours as requested</p>
</div>"""},
  {"h2":"Revisions, rush jobs and kill fees","html":"""<ul>
<li><strong>Revisions:</strong> include a set number of rounds (one or two is common) and state the rate for more. A revision is changes to the agreed brief — a new brief is a new job.</li>
<li><strong>Rush fees:</strong> if a client needs copy faster than your normal turnaround, charge a surcharge and show it as its own line.</li>
<li><strong>Kill fees:</strong> if a client cancels a project after you've started, a kill fee (a percentage of the agreed fee, set in your terms) compensates you for work done. Invoice it with a short explanation and the date of cancellation.</li>
<li><strong>Retainers:</strong> bill at the start of each month, and say whether unused hours roll over.</li>
</ul>"""},
  {"h2":"Rights and getting paid","html":"""<p>Clients usually expect to own the copy you write for them. A simple way to protect yourself is to state in your terms that <strong>rights in the final copy transfer to the client on payment in full</strong>. That's fair for both sides and gives you leverage if an invoice goes unpaid.</p>
<p>Other ways to get paid faster:</p>
<ol>
<li><strong>Take a deposit</strong> on new clients and larger projects.</li>
<li><strong>Invoice on delivery</strong> of the final draft or on approval, not weeks later.</li>
<li><strong>Quote the PO number</strong> and send invoices to the accounts payable address for corporate clients.</li>
<li><strong>Set short, clear terms</strong> (for example 14 days) and follow up on the day after the due date.</li>
</ol>
<div class="callout">
<p><strong>Terms wording you can adapt</strong></p>
<p>Fee includes two rounds of revisions on the agreed brief. Additional revisions are charged at [rate] per hour. Copyright in the final approved copy transfers to the client on receipt of payment in full. If the project is cancelled after work begins, a kill fee of [x]% of the project fee is payable.</p>
</div>"""},
  {"h2":"Invoicing a monthly retainer","html":"""<p>Retainers give you predictable income and give the client priority access to your time, but they need clear invoices so both sides can see what was used. Bill at the <strong>start of the month</strong> for that month, and list what the retainer covers:</p>
<table>
<thead><tr><th>Description</th><th>Amount</th></tr></thead>
<tbody>
<tr><td>Content retainer — October: up to 4 blog articles (approx. 1,000 words each) and 12 social captions</td><td>$2,000.00</td></tr>
<tr><td>Additional article requested 14 September (outside September's allowance)</td><td>$450.00</td></tr>
<tr><td>Total due</td><td>$2,450.00</td></tr>
</tbody>
</table>
<p>Figures are illustrative. Note that extra work from the previous month is added to the next retainer invoice as its own line, with the date it was requested.</p>
<ul>
<li>Say in your agreement whether <strong>unused allowance</strong> rolls over or expires at month end.</li>
<li>Send a short <strong>monthly summary</strong> of what was delivered alongside the invoice — it reminds the client of the value they're getting.</li>
<li>Agree a <strong>notice period</strong> for ending the retainer, such as one month, so the last invoice isn't a surprise.</li>
</ul>"""},
 {"h2":"Common mistakes and a checklist","html":"""<p>Mistakes to avoid:</p>
<ul>
<li>A single line saying "Copywriting — $2,000" with no deliverables.</li>
<li>Unlimited revisions by default.</li>
<li>Per-word pricing for short, strategic copy such as taglines and ads.</li>
<li>No kill fee clause, so cancelled projects pay nothing.</li>
<li>Sending invoices to your creative contact instead of accounts.</li>
</ul>
<p>Before you send, check:</p>
<ul>
<li>Every deliverable is named, with word counts or page counts where relevant</li>
<li>Pricing basis and included revisions are clear</li>
<li>Extras, rush fees or kill fees are separate lines</li>
<li>PO number, due date and payment details are included</li>
<li>The rights-on-payment clause is referenced in your terms</li>
</ul>
<p>Our free invoice maker makes it quick to list deliverables and download a professional PDF — no sign-up required.</p>"""},
 ],
 "faq":[
  {"q":"Should copywriters charge per word or per project?","a":"Per word suits articles and longer content; project fees suit defined deliverables such as web pages, email sequences and campaigns, where short copy can be high value. Many copywriters use both depending on the job."},
  {"q":"What is a kill fee?","a":"A kill fee is a payment due if a client cancels a project after work has started, usually a percentage of the agreed fee set out in your terms. It compensates you for the time already spent."},
  {"q":"When should I transfer copyright to the client?","a":"A common and fair approach is to state that rights in the final copy transfer to the client on receipt of payment in full. Put this in your terms and reference it on the invoice."},
 ],
 "related":[{"href":"/en/invoice","label":"Create an invoice"},{"href":"/en/blog/invoice-for-freelance-writers","label":"Invoicing for freelance writers"},{"href":"/en/blog/how-to-invoice-a-retainer","label":"How to invoice a retainer"}],
 "cta_href":"/en/invoice","cta_label":"Create a copywriting invoice free",
},

]
