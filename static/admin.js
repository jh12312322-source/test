function updateMoney(uuid){
    let balance = document.getElementById("input-" + uuid).value;
    let formData = new FormData();
    formData.append("uuid", uuid);
    formData.append("balance", balance);

    fetch("/update_money", {
        method: "POST",
        body: formData
    }).then(res => res.json())
      .then(data => {
          if(data.status === "success"){
              document.getElementById("balance-" + uuid).innerText = data.balance;
              alert(uuid + " 머니가 업데이트되었습니다.");
          } else {
              alert("업데이트 실패");
          }
      });
}
