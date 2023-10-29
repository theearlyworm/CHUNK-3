<template>
  <div class="container">
    <div class="menu">
      <img alt="logo" src="logo.svg" />
      <h4>Web3 Methods</h4>
      <div class="list">
        <a v-for="method in web3Methods" :key="method.id" :href="`#${method.id}`">{{ method.name }}</a>
      </div>
      <h4>Smart Contract</h4>
      <div class="list">
        <a v-for="method in smartContractMethods" :key="method.id" :href="`#${method.id}`">{{ method.name }}</a>
      </div>
      <h4>Custom Methods</h4>
      <div class="list">
        <a v-for="method in customMethods" :key="method.id" :href="`#${method.id}`">{{ method.name }}</a>
      </div>
    </div>
    <div class="methods">
      <div class="method warning">
        All transactions will be made on the mainnet!
      </div>
      <div class="method" v-for="method in methods" :key="method.id">
        <h3 :id="method.id">{{ method.name }}</h3>
        <p class="description">{{ method.description }}</p>
        <div class="divider"></div>
        <div class="action">
          <template v-if="method.inputs.length > 0">
            <label v-for="input in method.inputs" :key="input.name">{{ input.label }}</label>
            <input v-for="input in method.inputs" :key="input.name" type="text" :name="input.name" :placeholder="input.label" />
          </template>
          <a class="btn" :onclick="method.handler">Send Transaction</a>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      web3Methods: [
        { id: "eth-send-transaction", name: "Send ETH Transaction" },
        { id: "user-authentication", name: "User Authentication" },
        { id: "personal-sign", name: "Signing: Personal Sign" },
        { id: "sign-typed-data", name: "Signing: Sign Typed Data" },
      ],
      smartContractMethods: [
        { id: "erc20-transfer", name: "ERC20: Transfer" },
        { id: "erc20-approve", name: "ERC20: Approve" },
        { id: "erc20-transfer-from", name: "ERC20: TransferFrom" },
      ],
      customMethods: [
        { id: "fortmatic-compose", name: "Fortmatic: Compose" },
        { id: "fortmatic-deposit", name: "Fortmatic: Deposit" },
      ],
      methods: [
        { id: "eth-send-transaction", name: "web3.eth.sendTransaction", description: "Send a basic Ether transaction to the Ethereum network.", inputs: [
          { name: "value", label: "Value" },
          { name: "to", label: "To" }
        ], handler: "handleEthSendTransaction(this)" },
        { id: "user-authentication", name: "User Authentication", description: "There are many ways to authenticate a user and get their public address.", inputs: [], handler: "" },
        { id: "personal-sign", name: "sendAsync: personal_sign", description: "Signs data using a specific account (Legacy way).", inputs: [
          { name: "message", label: "Message" }
        ], handler: "handlePersonalSign(this)" },
        { id: "sign-typed-data", name: "sendAsync: eth_signTypedData", description: "Signs data using EIP-712.", inputs: [
          { name: "json", label: "JSON" }
        ], handler: "handleSignTypedData(this)" },
        { id: "erc20-transfer", name: "ERC20: Transfer", description: "Transfer selected ERC20 token.", inputs: [
          { name: "contract-address", label: "Select Token" },
          { name: "value", label: "Value" },
          { name: "to", label: "To" }
        ], handler: "handleERC20Transfer(this)" },
        { id: "erc20-approve", name: "ERC20: Approve", description: "Approve an address to transfer ERC20 token on your behalf.", inputs: [
          { name: "contract-address", label: "Select Token" },
          { name: "amount", label: "Amount" },
          { name: "address", label: "Address" }
        ], handler: "handleERC20Approve(this)" },
        { id: "erc20-transfer-from", name: "ERC20: TransferFrom", description: "Allows an approved address to send tokens from one account to another.", inputs: [
          { name: "contract-address", label: "Select Token" },
          { name: "value", label: "Value" },
          { name: "from", label: "From" },
          { name: "to", label: "To" }
        ], handler: "handleERC20TransferFrom(this)" },
        { id: "fortmatic-compose", name: "Fortmatic: Compose", description: "Edit and send a transaction to the Ethereum network.", inputs: [
          { name: "value", label: "Value" },
          { name: "to", label: "To" }
        ], handler: "handleComposeTransaction(this)" },
        { id: "fortmatic-deposit", name: "Fortmatic: Deposit", description: "Prompt users their QR code and Ethereum wallet address for deposits.", inputs: [], handler: "handleDeposit(this)" }
      ]
    }
  }
}
</script>