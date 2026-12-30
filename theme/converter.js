// QWERTY (US) <-> LEKPa, taken from Lithuanian_LEKPa.keylayout.
const QWERTY = "`1234567890-=qwertyuiop[]\\asdfghjkl;'zxcvbnm,./" + '~!@#$%^&*()_+QWERTYUIOP{}|ASDFGHJKL:"ZXCVBNM<>?';
const LEKPA = "`/\\.,f!wųį():qgrldčjuėę?='akstmpneioyzxcvžšbūąh" + '~"@{}F–WŲĮ„“;QGRLDČJUĖĘ[]_AKSTMPNEIOYZXCVŽŠBŪĄH';

function addConverter(container, label, from, to) {
	const lookup = new Map([...from].map((character, index) => [character, to[index]]));
	const heading = document.createElement("p");
	heading.textContent = label;
	const input = document.createElement("textarea");
	const output = document.createElement("textarea");
	input.setAttribute("aria-label", label);
	output.setAttribute("aria-label", "Rezultatas");
	output.readOnly = true;
	input.addEventListener("input", () => {
		output.value = [...input.value].map((character) => lookup.get(character) ?? character).join("");
	});
	container.append(heading, input, output);
}

const container = document.getElementById("lekp-converter");
addConverter(container, "Rašykite čia, kai norite iš QWERTY (English (United States)) versti į LEKPa:", QWERTY, LEKPA);
addConverter(container, "Rašykite čia, kai norite iš LEKPa versti į QWERTY (English (United States)):", LEKPA, QWERTY);
