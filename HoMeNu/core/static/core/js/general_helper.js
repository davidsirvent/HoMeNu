
// Scroll al final del documento.
function ScrollFinal(){
	setTimeout(() => {
		window.scrollTo({
		top: document.documentElement.scrollHeight,
		behavior: 'smooth'
	  });
	}, 300);
}

// Scroll al inicio del documento.
function ScrollTop(){
	setTimeout(() => {
	  window.scrollTo({
		top: 0,
		behavior: 'smooth'
	  });
	}, 300);
}
