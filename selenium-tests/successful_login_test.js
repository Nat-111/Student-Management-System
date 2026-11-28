const { Builder, By, until } = require("selenium-webdriver");

async function testSuccessfulLogin() {
    const driver = await new Builder()
        .forBrowser("chrome")
        .build();

    try {
        await driver.get("http://127.0.0.1:5000/login");

        await driver.findElement(By.name("email"))
            .sendKeys("mnomi4884@gmail.com");

        await driver.findElement(By.name("password"))
            .sendKeys("nomi123456");

        await driver.findElement(By.css("button"))
            .click();

        await driver.wait(
            until.urlContains("/students"),
            5000
        );

        console.log("Successful login test: PASSED");

    } catch (error) {
        console.log("Successful login test: FAILED");
        console.log(error.message);

    } finally {
        await driver.quit();
    }
}

testSuccessfulLogin();
