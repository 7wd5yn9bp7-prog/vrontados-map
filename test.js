const fs = require('fs');
const content = fs.readFileSync('index.html', 'utf8');

const focusVisibleMatches = content.match(/focus-visible/g);
console.log(`focus-visible matches: ${focusVisibleMatches ? focusVisibleMatches.length : 0}`);

const ariaMatches = content.match(/aria-/g);
console.log(`aria- matches: ${ariaMatches ? ariaMatches.length : 0}`);
