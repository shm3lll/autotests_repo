pm.test("Статус-код 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Content-Type содержит application/json", function () {
    pm.expect(pm.response.headers.get("Content-Type")).to.include("application/json");
});

pm.test("Время ответа меньше 2000 мс", function () {
    pm.expect(pm.response.responseTime).to.be.below(2000);
});

const user = pm.response.json();

pm.test("Структура JSON: есть все обязательные поля", function () {
    ["id", "name", "username", "email", "address", "phone", "website", "company"].forEach(function (field) {
        pm.expect(user).to.have.property(field);
    });
});

pm.test("Типы полей: id - число, name - строка", function () {
    pm.expect(user.id).to.be.a("number");
    pm.expect(user.name).to.be.a("string");
});

pm.test("Значения полей: id = 1, username = Bret", function () {
    pm.expect(user.id).to.eql(1);
    pm.expect(user.username).to.eql("Bret");
});

pm.test("Email имеет корректный формат", function () {
    pm.expect(user.email).to.match(/^[^@\s]+@[^@\s]+\.[^@\s]+$/);
});

pm.test("Адрес содержит город и координаты", function () {
    pm.expect(user.address).to.have.property("city");
    pm.expect(user.address.geo).to.have.property("lat");
    pm.expect(user.address.geo).to.have.property("lng");
});
