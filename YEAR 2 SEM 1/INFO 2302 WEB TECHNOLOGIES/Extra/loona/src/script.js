 let words = ["#", "U", "O"];
      let burn = document.querySelector(".change");
      let i = 0;

      setInterval(() => {
        burn.innerHTML = words[i];
        i = i < 2 ? i + 1 : 0;
      }, 500);